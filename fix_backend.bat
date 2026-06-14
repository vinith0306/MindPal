@echo off
echo ==========================================
echo FIXING BACKEND STARTUP
echo ==========================================

:: Switch to the correct relative path
cd /d "%~dp0backend"

echo Current Directory: %CD%

:: Check if the app module exists
if exist "app\main.py" (
    echo [OK] Correct directory found.
    echo Starting Uvicorn...
    ..\.venv\Scripts\python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
) else (
    echo [ERROR] app\main.py not found!
    echo Please make sure you are in the correct folder.
    dir
)

pause
