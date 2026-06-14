@echo off
title MindPal AWS S3 Database Backup
echo ==================================================
echo   RUNNING MINDPAL DATABASE BACKUP TO AWS S3...
echo ==================================================
echo.

:: Run python backup script
".\.venv\Scripts\python.exe" backend/scripts/backup_to_s3.py

echo.
echo ==================================================
echo   Process finished.
echo ==================================================
pause
