"""
Insurance Charge Prediction Model Training
Trains and saves the SVR model with proper data encoding
"""

import pandas as pd
import numpy as np
import joblib
import os
from sklearn.svm import SVR
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
import warnings
warnings.filterwarnings('ignore')

# Get the absolute path of this script's directory
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(SCRIPT_DIR, 'clean insuranse.csv')

# Try to find the better dataset
PROJECTS_CSV = r'C:\Users\shubh\OneDrive\Desktop\DATA-SCIENCE\PROJECTS\insurance_data.csv'

if os.path.exists(PROJECTS_CSV):
    CSV_PATH = PROJECTS_CSV
    print(f"Using dataset from: {PROJECTS_CSV}")
else:
    print(f"Using dataset from: {CSV_PATH}")

print("\n" + "="*60)
print("INSURANCE CHARGE PREDICTION - MODEL TRAINING")
print("="*60)
print(f"Training directory: {SCRIPT_DIR}")
print(f"Loading data from: {CSV_PATH}")
print("="*60 + "\n")

# Load data
print("Loading insurance data...")
df = pd.read_csv(CSV_PATH)

print(f"Dataset shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")
print(f"\nData types:")
print(df.dtypes)

# Create a copy for processing
df_processed = df.copy()

# Identify categorical columns
categorical_cols = df_processed.select_dtypes(include=['object']).columns.tolist()
print(f"\nCategorical columns: {categorical_cols}")

# Encode categorical variables
label_encoders = {}
for col in categorical_cols:
    le = LabelEncoder()
    df_processed[col] = le.fit_transform(df_processed[col])
    label_encoders[col] = le
    print(f"  {col}: {dict(zip(le.classes_, le.transform(le.classes_)))}")

# Prepare features and target
X = df_processed.drop('charges', axis=1)
y = df_processed['charges']

print(f"\nFeatures: {X.columns.tolist()}")
print(f"Target: charges")
print(f"Feature dtypes:")
print(X.dtypes)

# Store feature names for later use
feature_names = X.columns.tolist()

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"\nTraining set: {X_train.shape[0]} samples")
print(f"Test set: {X_test.shape[0]} samples")

# Scale features
print("\nScaling features...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train SVR model
print("Training SVR model...")
model = SVR(kernel='rbf', C=1000, gamma=0.1)
model.fit(X_train_scaled, y_train)

# Evaluate model
train_score = model.score(X_train_scaled, y_train)
test_score = model.score(X_test_scaled, y_test)

print(f"\nModel Performance:")
print(f"Training R² Score: {train_score:.4f}")
print(f"Test R² Score: {test_score:.4f}")

# Save model and preprocessing objects
print("\nSaving model and preprocessing objects...")
model_save_path = os.path.join(SCRIPT_DIR, 'insurance_model.pkl')
scaler_save_path = os.path.join(SCRIPT_DIR, 'scaler.pkl')
feature_names_save_path = os.path.join(SCRIPT_DIR, 'feature_names.pkl')
encoders_save_path = os.path.join(SCRIPT_DIR, 'label_encoders.pkl')

joblib.dump(model, model_save_path)
joblib.dump(scaler, scaler_save_path)
joblib.dump(feature_names, feature_names_save_path)
joblib.dump(label_encoders, encoders_save_path)

print(f"✓ Model saved at: {model_save_path}")
print(f"✓ Scaler saved at: {scaler_save_path}")
print(f"✓ Feature names saved at: {feature_names_save_path}")
print(f"✓ Label encoders saved at: {encoders_save_path}")
print("\nModel training complete!")
