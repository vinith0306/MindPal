import logging
import queue
import threading
import time
import os
import traceback
import boto3
from app.core.config import settings

# Global queue for log events
log_queue = queue.Queue()
cw_thread = None
should_stop = False

class CloudWatchQueueHandler(logging.Handler):
    """
    Custom logging handler that pushes log records onto an in-memory queue.
    """
    def emit(self, record):
        try:
            log_queue.put(record)
        except Exception:
            self.handleError(record)

def cloudwatch_worker(aws_access_key, aws_secret_key, region, log_group, log_stream):
    """
    Background worker thread that batches logs from the queue and sends them to AWS CloudWatch.
    """
    global should_stop
    
    print("[CloudWatch Logger] Worker thread started.")
    
    # Initialize boto3 CloudWatch logs client
    try:
        client = boto3.client(
            'logs',
            aws_access_key_id=aws_access_key,
            aws_secret_access_key=aws_secret_key,
            region_name=region
        )
        
        # Verify and create log group
        try:
            client.create_log_group(logGroupName=log_group)
            print(f"[CloudWatch Logger] Created log group: {log_group}")
        except client.exceptions.ResourceAlreadyExistsException:
            pass
        except Exception as e:
            print(f"[CloudWatch Logger] Error creating log group: {e}. Logging to CloudWatch may fail.")
            
        # Verify and create log stream
        try:
            client.create_log_stream(logGroupName=log_group, logStreamName=log_stream)
            print(f"[CloudWatch Logger] Created log stream: {log_stream}")
        except client.exceptions.ResourceAlreadyExistsException:
            pass
        except Exception as e:
            print(f"[CloudWatch Logger] Error creating log stream: {e}. Logging to CloudWatch may fail.")
            
    except Exception as e:
        print(f"[CloudWatch Logger] Failed to initialize CloudWatch client: {e}. CloudWatch logging disabled.")
        return

    sequence_token = None
    
    # Try to fetch current sequence token
    try:
        streams = client.describe_log_streams(
            logGroupName=log_group,
            logStreamNamePrefix=log_stream
        )
        if streams and 'logStreams' in streams and len(streams['logStreams']) > 0:
            sequence_token = streams['logStreams'][0].get('uploadSequenceToken')
    except Exception as e:
        print(f"[CloudWatch Logger] Error fetching sequence token: {e}")

    while not (should_stop and log_queue.empty()):
        events = []
        start_time = time.time()
        
        # Collect logs for up to 2 seconds or until we hit 50 logs
        while len(events) < 50 and (time.time() - start_time) < 2:
            try:
                # Poll the queue with a timeout
                record = log_queue.get(timeout=0.5)
                
                # Format the message
                log_time = int(record.created * 1000)
                # Create a readable formatted message
                log_msg = f"[{record.levelname}] [{record.name}] {record.getMessage()}"
                if record.exc_info:
                    log_msg += "\n" + "".join(traceback.format_exception(*record.exc_info))
                    
                events.append({
                    'timestamp': log_time,
                    'message': log_msg
                })
                log_queue.task_done()
            except queue.Empty:
                continue
            except Exception as e:
                print(f"[CloudWatch Logger] Error reading from queue: {e}")
                
        if events:
            # Sort events by timestamp (required by CloudWatch)
            events.sort(key=lambda x: x['timestamp'])
            
            kwargs = {
                'logGroupName': log_group,
                'logStreamName': log_stream,
                'logEvents': events
            }
            if sequence_token:
                kwargs['sequenceToken'] = sequence_token
                
            try:
                response = client.put_log_events(**kwargs)
                sequence_token = response.get('nextSequenceToken')
            except client.exceptions.InvalidSequenceTokenException as e:
                # If sequence token was invalid, retry with the expected token
                sequence_token = e.response['expectedSequenceToken']
                kwargs['sequenceToken'] = sequence_token
                try:
                    response = client.put_log_events(**kwargs)
                    sequence_token = response.get('nextSequenceToken')
                except Exception as ex:
                    print(f"[CloudWatch Logger] Error putting logs on retry: {ex}")
            except Exception as e:
                print(f"[CloudWatch Logger] Error putting logs: {e}")
                
        # Small sleep to avoid CPU spinning
        time.sleep(0.5)
        
    print("[CloudWatch Logger] Worker thread stopped.")

def setup_logging():
    """
    Configures application logging with Console, File (app.log), and CloudWatch handlers.
    """
    global cw_thread
    
    # Create logs directory if it doesn't exist
    log_file = "app.log"
    
    # Logging format
    log_format = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    
    # 1. Console Handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(log_format)
    console_handler.setLevel(logging.INFO)
    
    # 2. File Handler
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setFormatter(log_format)
    file_handler.setLevel(logging.INFO)
    
    # Root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)
    
    # Clear existing handlers to prevent duplicates
    if root_logger.handlers:
        root_logger.handlers.clear()
        
    root_logger.addHandler(console_handler)
    root_logger.addHandler(file_handler)
    
    # Configure uvicorn loggers
    for uvicorn_logger_name in ["uvicorn", "uvicorn.error", "uvicorn.access"]:
        u_logger = logging.getLogger(uvicorn_logger_name)
        u_logger.handlers.clear()
        u_logger.addHandler(console_handler)
        u_logger.addHandler(file_handler)
        u_logger.propagate = True
        
    # Check AWS credentials
    aws_id = settings.AWS_ACCESS_KEY_ID
    aws_secret = settings.AWS_SECRET_ACCESS_KEY
    region = settings.AWS_DEFAULT_REGION
    
    if aws_id and aws_secret:
        # Create CloudWatch Queue Handler
        cw_handler = CloudWatchQueueHandler()
        cw_handler.setLevel(logging.INFO)
        root_logger.addHandler(cw_handler)
        
        # Also add to uvicorn loggers
        for uvicorn_logger_name in ["uvicorn", "uvicorn.error", "uvicorn.access"]:
            logging.getLogger(uvicorn_logger_name).addHandler(cw_handler)
            
        # Start background worker thread
        cw_thread = threading.Thread(
            target=cloudwatch_worker,
            args=(aws_id, aws_secret, region, settings.CLOUDWATCH_LOG_GROUP, settings.CLOUDWATCH_LOG_STREAM),
            daemon=True
        )
        cw_thread.start()
        print("[CloudWatch Logger] CloudWatch background worker initialized.")
    else:
        print("[CloudWatch Logger] AWS credentials missing. Pushing to CloudWatch is disabled. Local file logging active.")
        
    # Test message
    logging.getLogger("app.system").info("✅ System logging initialized successfully.")
