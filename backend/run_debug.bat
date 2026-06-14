@echo off
echo ==========================================
echo BACKEND DEBUG STARTUP
echo ==========================================
echo Current Directory: %CD%

echo Checking if Port 8000 is free...
netstat -ano | findstr :8000

:: Ensure we are running with python
python --version

:: Try to start the server
echo Starting Uvicorn...
python -m uvicorn app.main:app --reload

:: Pause so we can see the error if it crashes
echo.
echo ==========================================
echo SERVER STOPPED
echo If you see an error above, please copy it.
echo ==========================================
pause
