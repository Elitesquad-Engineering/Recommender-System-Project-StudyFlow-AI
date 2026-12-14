@echo off
setlocal EnableExtensions
cd /d "%~dp0"
echo ==========================================================
echo StudyFlow AI - One-command release verification
 echo All automated tests use isolated temporary databases.
echo ==========================================================
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" verify_project.py
) else (
  py -3 verify_project.py
)
set "RESULT=%ERRORLEVEL%"
echo.
echo A summary is saved under verification_results\latest_verification.txt
if not "%RESULT%"=="0" echo Verification incomplete. Read the report before presenting.
pause
exit /b %RESULT%
