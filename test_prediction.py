"""
Test script to verify the prediction system works
"""

import sys
import os
import json

# Add the app directory to path
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

# Import the Flask app
from app import app, model, scaler, feature_names

def test_prediction():
    """Test the prediction endpoint"""
    print("\n" + "="*60)
    print("TESTING INSURANCE PREDICTION SYSTEM")
    print("="*60)
    
    # Check if model is loaded
    print(f"\n✓ Model loaded: {model is not None}")
    print(f"✓ Scaler loaded: {scaler is not None}")
    print(f"✓ Feature names loaded: {feature_names is not None}")
    
    if feature_names:
        print(f"\nFeatures expected: {feature_names}")
    
    # Test data - using encoded values for categorical features
    test_data = {
        'age': 25,
        'gender': 0,  # 0 = female, 1 = male
        'bmi': 22.5,
        'children': 0,
        'smoker': 0,  # 0 = no, 1 = yes
        'region': 0   # 0 = northeast, 1 = northwest, 2 = southeast, 3 = southwest
    }
    
    print(f"\nTest data: {test_data}")
    
    # Create a test client
    with app.test_client() as client:
        # Test the predict endpoint
        print("\nTesting /api/predict endpoint...")
        response = client.post('/api/predict',
                               data=json.dumps(test_data),
                               content_type='application/json')
        
        print(f"Response status: {response.status_code}")
        result = response.get_json()
        print(f"Response data: {json.dumps(result, indent=2)}")
        
        if result.get('success'):
            print(f"\n✓ Prediction successful!")
            print(f"  Predicted charge: ${result['predicted_charges']:.2f}")
        else:
            print(f"\n✗ Prediction failed!")
            print(f"  Error: {result.get('error')}")
    
    print("\n" + "="*60)

if __name__ == '__main__':
    test_prediction()
