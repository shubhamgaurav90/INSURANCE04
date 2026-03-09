#!/bin/bash

# Insurance Prediction System - Run Script (Linux/Mac)
# This script starts the Flask application

echo ""
echo "================================================"
echo "Insurance Charge Prediction System"
echo "================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed or not in PATH"
    exit 1
fi

# Check if model file exists
if [ ! -f "insurance_model.pkl" ]; then
    echo ""
    echo "Error: Model file not found!"
    echo "Please run: bash train.sh"
    echo ""
    exit 1
fi

echo ""
echo "Starting Flask application..."
echo ""
echo "Application will be available at: http://127.0.0.1:5000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Run the Flask app
python3 app.py
