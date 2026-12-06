@echo off
chcp 65001 >nul
title TB Dao tao - Mo cong tuong lua
net session >nul 2>nul
if errorlevel 1 (
  echo Can chay bang quyen Quan tri: bam chuot phai file nay, chon "Run as administrator".
  echo.
  pause
  exit /b 1
)
set PORT=8080
if not "%~1"=="" set PORT=%~1
netsh advfirewall firewall delete rule name="TB Dao tao - may chu noi bo" >nul 2>nul
netsh advfirewall firewall add rule name="TB Dao tao - may chu noi bo" dir=in action=allow protocol=TCP localport=%PORT% profile=any
echo.
echo Da cho phep cac may trong mang noi bo ket noi toi cong %PORT% cua may nay.
echo.
pause
