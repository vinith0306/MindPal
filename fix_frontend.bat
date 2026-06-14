@echo off
echo ==========================================
echo FIXING FRONTEND STARTUP
echo ==========================================

:: Switch to the correct relative path
cd /d "%~dp0frontend"
set "PATH=%~dp0node-v20.11.1-win-x64;%PATH%"

echo Current Directory: %CD%

:: Check if package.json exists
if exist "package.json" (
    echo [OK] Correct directory found.
    echo Starting Vite...
    npm run dev
) else (
    echo [ERROR] package.json not found!
    echo Please make sure you are in the correct folder.
    dir
)

pause
