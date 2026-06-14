from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import time
import logging

# Initialize logging configuration before anything else
from app.core.cloudwatch_logger import setup_logging
from app.core.cloudwatch_metrics import start_metrics_reporting
setup_logging()
start_metrics_reporting()

logger = logging.getLogger("app.requests")

from app.api import auth, journals, users, dashboard, chat, monitoring
from app.core.config import settings
from app.db.session import engine
from app.db.base import Base

# Create tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI-Based Mental Health Support System",
    description="Backend API for Mental Health Support System with AI Integration",
    version="1.0.0"
)

# Request Telemetry Middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    client_host = request.client.host if request.client else "unknown"
    method = request.method
    path = request.url.path
    
    try:
        response = await call_next(request)
        process_time = (time.time() - start_time) * 1000
        logger.info(
            f"{client_host} - \"{method} {path}\" {response.status_code} - {process_time:.2f}ms"
        )
        return response
    except Exception as e:
        process_time = (time.time() - start_time) * 1000
        logger.error(
            f"{client_host} - \"{method} {path}\" 500 - {process_time:.2f}ms - Error: {str(e)}",
            exc_info=True
        )
        raise e

# CORS Middleware
origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix=f"{settings.API_V1_STR}/auth", tags=["auth"])
app.include_router(users.router, prefix=f"{settings.API_V1_STR}/users", tags=["users"])
app.include_router(journals.router, prefix=f"{settings.API_V1_STR}/journals", tags=["journals"])
app.include_router(dashboard.router, prefix=f"{settings.API_V1_STR}/dashboard", tags=["dashboard"])
app.include_router(chat.router, prefix=f"{settings.API_V1_STR}/chat", tags=["chat"])
app.include_router(monitoring.router, prefix=f"{settings.API_V1_STR}/monitoring", tags=["monitoring"])


from fastapi.responses import HTMLResponse

@app.get("/", response_class=HTMLResponse)
def root():
    return """
    <html>
        <head>
            <title>MindPal API</title>
            <style>
                body { font-family: sans-serif; text-align: center; padding-top: 50px; }
                h1 { color: #4F46E5; }
                p { color: #6B7280; }
                a { color: #4F46E5; text-decoration: none; font-weight: bold; }
            </style>
        </head>
        <body>
            <h1>✅ Backend is Running!</h1>
            <p>This is the API server. For the app interface, visit:</p>
            <p><a href="http://localhost:5173">http://localhost:5173</a></p>
        </body>
    </html>
    """
