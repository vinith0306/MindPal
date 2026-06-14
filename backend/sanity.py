from fastapi import FastAPI
import uvicorn
import sys

app = FastAPI()

@app.get("/")
def root():
    return {"status": "ok", "message": "Sanity Check Passed"}

if __name__ == "__main__":
    print(f"Python Location: {sys.executable}")
    print("Starting Sanity Check Server on Port 8000...")
    uvicorn.run(app, host="127.0.0.1", port=8000)
