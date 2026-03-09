"""
Test script to verify Insurance Prediction System is working correctly
"""

import requests
import json

def test_system():
    """Test the Insurance Prediction System"""
    
    BASE_URL = "http://127.0.0.1:5000"
    
    print("\n" + "="*60)
    print("INSURANCE PREDICTION SYSTEM - TEST SUITE")
    print("="*60 + "\n")
    
    # Test 1: System Info
    print("TEST 1: Checking System Information...")
    try:
        response = requests.get(f"{BASE_URL}/api/system-info")
        data = response.json()
        if data.get('system') == 'Insurance Charge Prediction':
            print("✓ PASS: This is the Insurance Charge Prediction System")
            print(f"  - System: {data.get('system')}")
            print(f"  - Model Type: {data.get('model_type')}")
            print(f"  - Model Loaded: {data.get('model_loaded')}")
        else:
            print("✗ FAIL: System appears to be wrong system")
            print(f"  Response: {data}")
    except Exception as e:
        print(f"✗ FAIL: Could not connect to system")
        print(f"  Error: {e}")
        print(f"  Make sure Flask app is running on {BASE_URL}")
        return
    
    print()
    
    # Test 2: Statistics
    print("TEST 2: Loading Statistics...")
    try:
        response = requests.get(f"{BASE_URL}/api/stats")
        data = response.json()
        if data.get('success'):
            stats = data.get('stats', {})
            print("✓ PASS: Statistics loaded successfully")
            print(f"  - Total Records: {stats.get('total_records')}")
            print(f"  - Average Charge: ${stats.get('average_charge'):,.2f}")
            print(f"  - Min Charge: ${stats.get('min_charge'):,.2f}")
            print(f"  - Max Charge: ${stats.get('max_charge'):,.2f}")
        else:
            print("✗ FAIL: Could not load statistics")
            print(f"  Error: {data.get('error')}")
    except Exception as e:
        print(f"✗ FAIL: Error loading statistics")
        print(f"  Error: {e}")
    
    print()
    
    # Test 3: Prediction
    print("TEST 3: Making a Test Prediction...")
    test_input = {
        "age": 35,
        "sex": 0,
        "bmi": 27.5,
        "children": 2,
        "smoker": 0,
        "region": 1
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/predict", json=test_input)
        data = response.json()
        if data.get('success'):
            prediction = data.get('predicted_charges')
            print("✓ PASS: Prediction successful")
            print(f"  - Input: Age=35, Sex=Male, BMI=27.5, Children=2, Smoker=No, Region=Northwestern")
            print(f"  - Predicted Charge: ${prediction:,.2f}")
            print(f"  - Message: {data.get('message')}")
        else:
            print("✗ FAIL: Prediction failed")
            print(f"  Error: {data.get('error')}")
    except Exception as e:
        print(f"✗ FAIL: Error making prediction")
        print(f"  Error: {e}")
    
    print()
    print("="*60)
    print("TEST SUITE COMPLETE")
    print("="*60 + "\n")


if __name__ == "__main__":
    print("\nIMPORTANT: Make sure the Flask app is running!")
    print("In another terminal/command prompt, run:")
    print("  python app.py")
    print("\nPress Enter once the Flask app is running...")
    input()
    
    test_system()
