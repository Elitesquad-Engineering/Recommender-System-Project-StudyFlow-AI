@echo off
setlocal
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" -m backend.backup_db
) else (
  py -3 -m backend.backup_db
)
pause
