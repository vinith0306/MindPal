@echo off
echo ==========================================
echo      MIndPal System Health Check
echo ==========================================
echo.

echo [1/3] Checking Python Version...
python --version
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Python is not installed or not in PATH!
    pause
    exit /b
)
echo Python is OK.
echo.

echo [2/3] Checking Backend Connectivity...
curl -v http://127.0.0.1:8000/
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [ERROR] Could not connect to Backend!
    echo It seems the Backend is NOT running or crashed.
) else (
    echo.
    echo [SUCCESS] Backend is running and reachable!
)
echo.

echo [3/3] Checking Database File...
if exist "sql_app.db" (
    echo [INFO] Database file found.
) else (
    echo [WARNING] Database file NOT found. It should be created on startup.
)

echo.
echo ==========================================
echo Health Check Complete.
echo Please take a screenshot of this window if there are errors.
pause
