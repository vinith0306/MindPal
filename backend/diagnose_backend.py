import sys
import traceback
import uvicorn
from app.main import app

print("Attempting to start backend diagnostic...")

try:
    uvicorn.run(app, host="127.0.0.1", port=8002)
except Exception:
    with open("backend_error.log", "w") as f:
        f.write(traceback.format_exc())
    print("Backend failed. Error log written.")
