@echo off
cd /d "%~dp0"
py -3 install.py --check %*
set "RC=%errorlevel%"
echo.
pause
exit /b %RC%
