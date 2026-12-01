@echo off
cd /d "%~dp0"
py -3 install.py --apply %*
set "RC=%errorlevel%"
echo.
pause
exit /b %RC%
