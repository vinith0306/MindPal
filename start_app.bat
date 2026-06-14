@echo off
echo ==================================================
echo   MINDPAL ALL-IN-ONE LAUNCHER
echo ==================================================

:: Get the directory where this script is located
set "ROOT_DIR=%~dp0"

echo Root Directory: %ROOT_DIR%

:: 1. AUTO-KILL ZOMBIE PROCESSES
echo [INFO] Running Python Cleanup...
"%ROOT_DIR%.venv\Scripts\python" "%ROOT_DIR%clean_ports.py"

:: 1. Start MongoDB in a new window
echo.
echo [1/3] Launching MongoDB...
start "MindPal Database" cmd /k "%ROOT_DIR%start_mongo.bat"

:: 2. Start Backend in a new window
echo.
echo [2/3] Launching Backend Server...
start "MindPal Backend" cmd /k "cd /d "%ROOT_DIR%backend" && echo Starting Python Server... && ..\.venv\Scripts\python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000"

:: 3. Start Frontend in a new window
echo.
echo [3/3] Launching Frontend Server...
start "MindPal Frontend" cmd /k "cd /d "%ROOT_DIR%frontend" && set "PATH=%ROOT_DIR%node-v20.11.1-win-x64;%PATH%" && echo Starting Vite Server... && npm run dev"

echo.
echo ==================================================
echo   DONE!
echo ==================================================
echo.
echo Please check the two new windows that just popped up.
echo If they close immediately, there is an error.
echo.
echo Access your app here: http://localhost:5173
echo.
pause
