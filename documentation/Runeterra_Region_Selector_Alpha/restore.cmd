@echo off
cd /d "%~dp0"
py -3 install.py --restore %*
set "RC=%errorlevel%"
echo.
pause
exit /b %RC%
