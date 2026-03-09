@echo off
REM Insurance Prediction System - Training Script
REM This script trains the machine learning model

echo.
echo ================================================
echo Insurance Charge Prediction - Model Training
echo ================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Run the training script
echo Running training script...
python train_model.py

if errorlevel 1 (
    echo.
    echo Error: Training failed
    pause
    exit /b 1
)

echo.
echo ================================================
echo Training completed successfully!
echo You can now run the Flask app with: run.bat
echo ================================================
echo.
pause
