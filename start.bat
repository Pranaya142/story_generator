@echo off
echo ========================================
echo AI Story Generator - Quick Start Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo X Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

echo [OK] Python found
echo.

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo X Error installing dependencies. Please check the error messages above.
    pause
    exit /b 1
)

echo [OK] All dependencies installed successfully!
echo.

REM Run the app
echo ========================================
echo Starting the Story Generator App...
echo ========================================
echo.
echo The app will open in your browser at: http://localhost:8501
echo For mobile access on same WiFi: Find your IP and use http://YOUR_IP:8501
echo.
echo Press Ctrl+C to stop the server
echo.

streamlit run story_generator_enhanced.py
pause
