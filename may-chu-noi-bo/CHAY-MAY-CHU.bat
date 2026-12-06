@echo off
chcp 65001 >nul
set PYTHONUTF8=1
cd /d "%~dp0"
title TB Dao tao - May chu noi bo
where py >nul 2>nul && (py -3 server.py %* & goto :end)
where python >nul 2>nul && (python server.py %* & goto :end)
echo Chua cai Python. Tai ban Python 3 tai https://www.python.org/downloads/ (nho tick 'Add python.exe to PATH').
:end
echo.
pause
