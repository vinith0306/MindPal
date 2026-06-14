@echo off
echo [CLEANUP] Checking for zombie processes (PowerShell)...

:: Kill Backend (8000)
powershell -Command "Get-NetTCPConnection -LocalPort 8000 -ErrorAction SilentlyContinue | ForEach-Object { Stop-Process -Id $_.OwningProcess -Force }"

:: Kill Frontend (5173)
powershell -Command "Get-NetTCPConnection -LocalPort 5173 -ErrorAction SilentlyContinue | ForEach-Object { Stop-Process -Id $_.OwningProcess -Force }"

echo [CLEANUP] Ports 8000 and 5173 should be free.
exit /b 0
