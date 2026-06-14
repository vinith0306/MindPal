from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import text
import psutil
import time
import os
import platform
import boto3
from motor.motor_asyncio import AsyncIOMotorClient

from app.api import deps
from app.core.config import settings

router = APIRouter()
START_TIME = time.time()

@router.get("/health")
async def get_system_health(db: Session = Depends(deps.get_db)):
    """
    Check connectivity to SQL, NoSQL, and Cloud services (S3).
    """
    health_status = {
        "status": "healthy",
        "timestamp": time.time(),
        "services": {}
    }
    
    # 1. SQL Database Health Check (MySQL)
    try:
        db.execute(text("SELECT 1"))
        health_status["services"]["mysql"] = {"status": "healthy"}
    except Exception as e:
        health_status["status"] = "unhealthy"
        health_status["services"]["mysql"] = {
            "status": "unhealthy",
            "error": str(e)
        }
        
    # 2. NoSQL Database Health Check (MongoDB)
    try:
        from app.db.session import mongo_client
        await mongo_client.admin.command('ismaster')
        health_status["services"]["mongodb"] = {
            "status": "healthy",
            "nodes": list(mongo_client.nodes)
        }
    except Exception as e:
        health_status["status"] = "unhealthy"
        health_status["services"]["mongodb"] = {
            "status": "unhealthy",
            "error": str(e),
            "debug_env_server": os.getenv("MONGO_SERVER"),
            "debug_env_port": os.getenv("MONGO_PORT"),
            "debug_settings_server": settings.MONGO_SERVER,
            "debug_settings_port": settings.MONGO_PORT
        }

        
    # 3. AWS Cloud S3 Health Check
    try:
        aws_id = os.getenv("AWS_ACCESS_KEY_ID", settings.AWS_ACCESS_KEY_ID)
        aws_secret = os.getenv("AWS_SECRET_ACCESS_KEY", settings.AWS_SECRET_ACCESS_KEY)
        region = os.getenv("AWS_DEFAULT_REGION", settings.AWS_DEFAULT_REGION)
        
        if aws_id and aws_secret:
            s3_client = boto3.client(
                's3',
                aws_access_key_id=aws_id,
                aws_secret_access_key=aws_secret,
                region_name=region
            )
            # Do a fast cheap operation (list buckets or check head bucket if bucket name is set)
            bucket_name = os.getenv("AWS_S3_BUCKET", "mindpal-backups-vinith")
            s3_client.list_buckets()
            health_status["services"]["aws_s3"] = {
                "status": "healthy",
                "bucket": bucket_name
            }
        else:
            health_status["services"]["aws_s3"] = {
                "status": "unconfigured",
                "message": "AWS credentials missing in environment"
            }
    except Exception as e:
        # We don't mark the whole system unhealthy just because S3 fails
        health_status["services"]["aws_s3"] = {
            "status": "unhealthy",
            "error": str(e)
        }
        
    # 4. AWS CloudWatch Health Check
    try:
        if aws_id and aws_secret:
            cw_client = boto3.client(
                'logs',
                aws_access_key_id=aws_id,
                aws_secret_access_key=aws_secret,
                region_name=region
            )
            cw_client.describe_log_groups(limit=1)
            health_status["services"]["aws_cloudwatch"] = {"status": "healthy"}
        else:
            health_status["services"]["aws_cloudwatch"] = {
                "status": "unconfigured",
                "message": "AWS credentials missing in environment"
            }
    except Exception as e:
        health_status["services"]["aws_cloudwatch"] = {
            "status": "unhealthy",
            "error": str(e)
        }

    return health_status

@router.get("/metrics")
def get_system_metrics():
    """
    Get CPU, RAM, Disk usage, and process stats.
    """
    try:
        # System resource usage
        cpu_percent = psutil.cpu_percent(interval=None)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        
        # Current python process resource usage
        process = psutil.Process(os.getpid())
        process_memory = process.memory_info().rss / (1024 * 1024) # MB
        
        uptime = time.time() - START_TIME
        
        return {
            "system": {
                "cpu_percent": cpu_percent,
                "memory_total_gb": round(memory.total / (1024**3), 2),
                "memory_used_gb": round(memory.used / (1024**3), 2),
                "memory_percent": memory.percent,
                "disk_total_gb": round(disk.total / (1024**3), 2),
                "disk_used_gb": round(disk.used / (1024**3), 2),
                "disk_percent": disk.percent
            },
            "process": {
                "pid": os.getpid(),
                "memory_rss_mb": round(process_memory, 2),
                "uptime_seconds": round(uptime, 2),
                "platform": platform.system(),
                "platform_release": platform.release()
            }
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch system metrics: {str(e)}"
        )

@router.get("/logs")
def get_application_logs(lines: int = 100):
    """
    Read the tail of the local application log file.
    """
    log_file = "app.log"
    if not os.path.exists(log_file):
        return {"logs": ["Log file has not been created yet."]}
        
    try:
        with open(log_file, "r", encoding="utf-8", errors="ignore") as f:
            # Efficiently read the last N lines
            content = f.readlines()
            last_lines = content[-lines:] if len(content) > lines else content
            # Strip newline characters for clean JSON transport
            clean_lines = [line.strip() for line in last_lines]
            return {"logs": clean_lines}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to read logs: {str(e)}"
        )
