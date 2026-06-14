@echo off
echo ==========================================
echo   SYSTEM RESET & CLEANUP
echo ==========================================

echo [1/3] Killing all Python processes (clearing locks)...
taskkill /F /IM python.exe /T
taskkill /F /IM node.exe /T

echo [2/3] Removing locked database...
if exist "backend\sql_app.db" (
    del "backend\sql_app.db"
    echo Database deleted.
) else (
    echo Database file not found (clean).
)

echo [3/3] Cleanup complete.
echo.
echo Please run 'start_app.bat' again to restart fresh.
pause
