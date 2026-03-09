#!/bin/bash

# Insurance Prediction System - Training Script (Linux/Mac)
# This script trains the machine learning model

echo ""
echo "================================================"
echo "Insurance Charge Prediction - Model Training"
echo "================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed or not in PATH"
    exit 1
fi

# Run the training script
echo "Running training script..."
python3 train_model.py

if [ $? -ne 0 ]; then
    echo ""
    echo "Error: Training failed"
    exit 1
fi

echo ""
echo "================================================"
echo "Training completed successfully!"
echo "You can now run the Flask app with: bash run.sh"
echo "================================================"
echo ""
