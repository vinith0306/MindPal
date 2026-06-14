@echo off
echo Starting MongoDB Server (Safe Mode)...

:: Create data and log directories if they don't exist
if not exist ".\data\db" mkdir ".\data\db"
if not exist ".\data\log" mkdir ".\data\log"

:: Remove old lock file if it exists (fixes startup after crash)
if exist ".\data\db\mongod.lock" del ".\data\db\mongod.lock"

echo Data Directory: .\data\db
echo Logs: .\data\log\mongod.log

:: Start MongoDB with:
:: 1. Local dbpath
:: 2. Local logpath (avoids Permission Denied in Program Files)
:: 3. Disable FTDC (Diagnostic Data) which is causing your specific crash
"C:\Program Files\MongoDB\Server\8.3\bin\mongod.exe" --dbpath ".\data\db" --logpath ".\data\log\mongod.log" --setParameter diagnosticDataCollectionEnabled=false --bind_ip 127.0.0.1 --port 27018

pause
