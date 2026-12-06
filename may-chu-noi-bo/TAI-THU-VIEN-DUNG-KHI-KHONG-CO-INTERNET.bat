@echo off
chcp 65001 >nul
set PYTHONUTF8=1
cd /d "%~dp0"
where py >nul 2>nul && (py -3 server.py --tai-thu-vien & goto :end)
where python >nul 2>nul && (python server.py --tai-thu-vien & goto :end)
echo Chua cai Python.
:end
pause
