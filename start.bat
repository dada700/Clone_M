@echo off
title Clone Mind - Windows Launcher
echo Starting Clone Mind Local Agent...
set OLLAMA_ORIGINS=*
start "" "index.html"
python --version >nul 2>&1
if %errorlevel%==0 (
    echo Python detected. Running CLI agent...
    python agent.py
) else (
    echo Python not installed. Launched Universal Web UI in your browser!
)
pause
