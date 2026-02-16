@echo off
REM Zenith Steels Multi-Agent Assistant - Quick Start Script (Windows)

echo ==========================================
echo Zenith Steels Multi-Agent Assistant
echo Quick Start Setup
echo ==========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher
    pause
    exit /b 1
)

echo Python found
echo.

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo ==========================================
echo Setup Complete!
echo ==========================================
echo.
echo To start using Zenith Steels Assistant:
echo.
echo 1. Start the Backend Server:
echo    cd backend
echo    python app.py
echo.
echo 2. In another terminal, open the Frontend:
echo    cd frontend
echo    Open index.html in your browser
echo.
echo    OR use Python server:
echo    python -m http.server 8000
echo    Then visit http://localhost:8000
echo.
echo ==========================================
pause
