@echo off
title Multimodal Attendance & Engagement Agent - Launcher
color 0B
cls
echo =====================================================================
echo    MULTIMODAL ATTENDANCE & ENGAGEMENT AGENT - LAUNCHER
echo =====================================================================
echo.
echo [1/3] Checking Python environment...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python 3.9+ from https://www.python.org/
    pause
    exit /b
)

echo [2/3] Installing dependencies and initializing database...
python -m pip install -r requirements.txt --quiet
python seed_data.py

echo.
echo [3/3] Starting Web Server & Launching Browser...
echo URL: http://127.0.0.1:5000
echo.
echo ---------------------------------------------------------------------
echo Demo Login Credentials:
echo   Teacher: teacher@academy.edu  /  Password: TeacherPass123!
echo   Admin:   admin@academy.edu    /  Password: AdminPass123!
echo ---------------------------------------------------------------------
echo.

:: Open browser automatically after 2 seconds
start "" http://127.0.0.1:5000

:: Run the Flask server
python app.py
pause
