@echo off
echo Starting Frontend Server...
set "PATH=%~dp0node-v20.11.1-win-x64;%PATH%"
cd frontend
npm run dev
pause
