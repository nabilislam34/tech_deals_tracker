@echo off
title Tech Deals Alert
cd /d "%~dp0"
echo Starting Tech Deals Alert server...
echo Dashboard: http://localhost:5000
echo.
echo Press Ctrl+C to stop.
echo.
python main.py
pause
