import threading
import time
import os
import psutil
import boto3
import logging
from app.core.config import settings

logger = logging.getLogger("app.metrics")
metrics_thread = None
should_stop = False

def metrics_worker(aws_access_key, aws_secret_key, region):
    global should_stop
    print("[CloudWatch Metrics] Background metrics worker thread started.")
    
    try:
        client = boto3.client(
            'cloudwatch',
            aws_access_key_id=aws_access_key,
            aws_secret_access_key=aws_secret_key,
            region_name=region
        )
    except Exception as e:
        print(f"[CloudWatch Metrics] Failed to initialize CloudWatch client: {e}")
        return

    # Send first metrics data point immediately
    send_metrics(client)

    while not should_stop:
        # Sleep for 60 seconds between data points
        for _ in range(60):
            if should_stop:
                break
            time.sleep(1)
            
        if not should_stop:
            send_metrics(client)

    print("[CloudWatch Metrics] Worker thread stopped.")

def send_metrics(client):
    try:
        # Collect system resource usage
        cpu_percent = psutil.cpu_percent(interval=None)
        memory = psutil.virtual_memory()
        memory_percent = memory.percent
        
        # Collect process memory usage
        process = psutil.Process(os.getpid())
        process_memory_mb = process.memory_info().rss / (1024 * 1024)
        
        # Publish to CloudWatch
        client.put_metric_data(
            Namespace='MindPal/Metrics',
            MetricData=[
                {
                    'MetricName': 'SystemCPUUsage',
                    'Value': cpu_percent,
                    'Unit': 'Percent'
                },
                {
                    'MetricName': 'SystemMemoryUsage',
                    'Value': memory_percent,
                    'Unit': 'Percent'
                },
                {
                    'MetricName': 'ProcessMemoryRSS',
                    'Value': process_memory_mb,
                    'Unit': 'Megabytes'
                }
            ]
        )
        print("[CloudWatch Metrics] Custom metrics pushed successfully.")
    except Exception as e:
        print(f"[CloudWatch Metrics] Error pushing custom metrics: {e}")

def start_metrics_reporting():
    global metrics_thread
    
    aws_id = settings.AWS_ACCESS_KEY_ID
    aws_secret = settings.AWS_SECRET_ACCESS_KEY
    region = settings.AWS_DEFAULT_REGION
    
    if aws_id and aws_secret:
        metrics_thread = threading.Thread(
            target=metrics_worker,
            args=(aws_id, aws_secret, region),
            daemon=True
        )
        metrics_thread.start()
        print("[CloudWatch Metrics] Custom metrics thread initialized.")
    else:
        print("[CloudWatch Metrics] AWS credentials missing. Pushing custom metrics is disabled.")
