@echo off
cd /d "%~dp0"
start /B "" python main.py >logs.txt 2>&1
timeout /t 2 /nobreak >nul
echo Server started. Dashboard: http://localhost:5000
