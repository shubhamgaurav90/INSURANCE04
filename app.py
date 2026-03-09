"""
Insurance Charge Prediction Flask Application
Backend API for predicting insurance charges
"""

from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
import joblib
import os
import warnings
warnings.filterwarnings('ignore')

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

# Get the absolute path of this script's directory
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Load model and preprocessing objects
MODEL_PATH = os.path.join(SCRIPT_DIR, 'insurance_model.pkl')
SCALER_PATH = os.path.join(SCRIPT_DIR, 'scaler.pkl')
FEATURE_NAMES_PATH = os.path.join(SCRIPT_DIR, 'feature_names.pkl')
ENCODERS_PATH = os.path.join(SCRIPT_DIR, 'label_encoders.pkl')
CSV_PATH = os.path.join(SCRIPT_DIR, 'clean insuranse.csv')

# Try to find the better CSV if it exists
PROJECTS_CSV = r'C:\Users\shubh\OneDrive\Desktop\DATA-SCIENCE\PROJECTS\insurance_data.csv'
if os.path.exists(PROJECTS_CSV):
    CSV_PATH = PROJECTS_CSV

print("\n" + "="*60)
print("INSURANCE CHARGE PREDICTION SYSTEM")
print("="*60)
print(f"Script directory: {SCRIPT_DIR}")
print(f"CSV file: {CSV_PATH}")
print(f"Model path: {MODEL_PATH}")
print("="*60 + "\n")

# Check if model exists
if not os.path.exists(MODEL_PATH):
    print(f"Warning: Model file '{MODEL_PATH}' not found. Please run train_model.py first.")
    model = None
    scaler = None
    feature_names = None
    label_encoders = None
else:
    try:
        print("Loading model...")
        model = joblib.load(MODEL_PATH)
        print("Loading scaler...")
        scaler = joblib.load(SCALER_PATH)
        print("Loading feature names...")
        feature_names = joblib.load(FEATURE_NAMES_PATH)
        
        # Try to load label encoders
        label_encoders = None
        if os.path.exists(ENCODERS_PATH):
            print("Loading label encoders...")
            label_encoders = joblib.load(ENCODERS_PATH)
        
        print("✓ Model and preprocessing objects loaded successfully")
    except Exception as e:
        print(f"Error loading model: {e}")
        model = None
        scaler = None
        feature_names = None
        label_encoders = None


@app.route('/')
def home():
    """Home page with prediction form"""
    return render_template('index.html')


@app.route('/api/system-info', methods=['GET'])
def system_info():
    """Verify this is the Insurance Prediction system"""
    return jsonify({
        'success': True,
        'system': 'Insurance Charge Prediction',
        'version': '1.0',
        'model_type': 'Support Vector Regression (SVR)',
        'dataset': 'insurance_data.csv',
        'features': feature_names if feature_names is not None else [],
        'model_loaded': model is not None
    })


@app.route('/api/predict', methods=['POST'])
def predict():
    """API endpoint for insurance charge prediction"""
    try:
        if model is None or scaler is None:
            return jsonify({
                'success': False,
                'error': 'Model not loaded. Please train the model first using train_model.py'
            }), 500

        # Get JSON data from request
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'error': 'No data provided'
            }), 400

        # Create feature array in correct order
        try:
            features = []
            processed_data = {}
            
            for feature in feature_names:
                if feature not in data:
                    return jsonify({
                        'success': False,
                        'error': f'Missing feature: {feature}'
                    }), 400
                
                value = data[feature]
                
                # Handle categorical encoding
                if label_encoders and feature in label_encoders:
                    # Get the encoder for this feature
                    encoder = label_encoders[feature]
                    # Map the value using the encoder's classes
                    # For binary features, convert 0/1 to the actual classes
                    if value == "0" or value == 0:
                        encoded_value = 0
                    elif value == "1" or value == 1:
                        encoded_value = 1
                    else:
                        # Try to encode the actual string value
                        encoded_value = encoder.transform([str(value)])[0]
                    features.append(float(encoded_value))
                    processed_data[feature] = encoded_value
                else:
                    features.append(float(value))
                    processed_data[feature] = float(value)
            
            # Convert to numpy array and reshape
            X = np.array(features).reshape(1, -1)
            
            # Scale features
            X_scaled = scaler.transform(X)
            
            # Make prediction
            prediction = model.predict(X_scaled)[0]
            
            return jsonify({
                'success': True,
                'predicted_charges': round(prediction, 2),
                'message': f'Predicted insurance charge: ${prediction:.2f}'
            })
        
        except ValueError as e:
            return jsonify({
                'success': False,
                'error': f'Invalid input values: {str(e)}'
            }), 400

    except Exception as e:
        print(f"Error during prediction: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/features', methods=['GET'])
def get_features():
    """API endpoint to get feature names"""
    if feature_names is None:
        return jsonify({
            'success': False,
            'error': 'Model not loaded'
        }), 500
    
    return jsonify({
        'success': True,
        'features': feature_names
    })


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """API endpoint to get dataset statistics"""
    try:
        df = pd.read_csv(CSV_PATH)
        stats = {
            'total_records': len(df),
            'average_charge': round(df['charges'].mean(), 2),
            'min_charge': round(df['charges'].min(), 2),
            'max_charge': round(df['charges'].max(), 2),
            'median_charge': round(df['charges'].median(), 2)
        }
        return jsonify({
            'success': True,
            'stats': stats
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    print("\n" + "="*50)
    print("Insurance Prediction Flask App")
    print("="*50)
    app.run(debug=True, host='127.0.0.1', port=5000)
