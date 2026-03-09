@echo off
REM Insurance Prediction System - Run Script
REM This script starts the Flask application

echo.
echo ================================================
echo Insurance Charge Prediction System
echo ================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Check if model file exists
if not exist "insurance_model.pkl" (
    echo.
    echo Error: Model file not found!
    echo Please run: train.bat
    echo.
    pause
    exit /b 1
)

echo.
echo Starting Flask application...
echo.
echo Application will be available at: http://127.0.0.1:5000
echo.
echo Press Ctrl+C to stop the server
echo.

REM Run the Flask app
python app.py

pause
