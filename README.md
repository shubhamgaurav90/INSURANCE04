# Insurance Charge Prediction System

A machine learning-powered web application that predicts insurance charges based on personal health and demographic information.

## Features

- **Machine Learning Model**: Support Vector Regression (SVR) trained on insurance data
- **Web Interface**: Clean, responsive, and user-friendly frontend
- **Real-time Predictions**: Get instant insurance charge estimates
- **Dataset Statistics**: View comprehensive statistics about the training data
- **Mobile Responsive**: Works seamlessly on desktop, tablet, and mobile devices

## Project Structure

```
INSURANCE_PREDICTION/
├── clean insuranse.csv          # Training dataset
├── app.py                        # Flask backend application
├── train_model.py               # Model training script
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── templates/
│   └── index.html              # Frontend HTML
└── static/
    ├── css/
    │   └── style.css           # Frontend styling
    └── js/
        └── script.js           # Frontend logic
```

## Installation & Setup

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Step 1: Install Dependencies

```bash
# Navigate to the insurance prediction directory
cd INSURANCE_PREDICTION

# Install required packages
pip install -r requirements.txt
```

### Step 2: Train the Model

Before running the application, you need to train the machine learning model:

```bash
python train_model.py
```

This will:
- Load the insurance dataset (`clean insuranse.csv`)
- Train the SVR model on the data
- Save the trained model, scaler, and feature names as pickle files
- Display model performance metrics

Expected output:
```
Loading insurance data...
Dataset shape: (xxx, 7)
...
✓ Model saved as 'insurance_model.pkl'
✓ Scaler saved as 'scaler.pkl'
✓ Feature names saved as 'feature_names.pkl'
Model training complete!
```

### Step 3: Run the Application

```bash
python app.py
```

The application will start on:
```
http://127.0.0.1:5000
```

Open this URL in your web browser to access the Insurance Charge Predictor.

## How to Use

1. **Enter Your Information**:
   - Age (years)
   - Sex (Male/Female)
   - BMI (Body Mass Index in kg/m²)
   - Number of Children/Dependents
   - Smoking Status (Yes/No)
   - Region (Northeast, Northwest, Southeast, Southwest)

2. **Click "Predict Charges"**: The model will process your input and generate a prediction

3. **View Results**: See your estimated annual insurance charges and dataset statistics

## Model Information

### Algorithm
- **Type**: Supervised Learning (Regression)
- **Model**: Support Vector Regression (SVR)
- **Kernel**: RBF (Radial Basis Function)
- **Features Scaled**: Yes (StandardScaler)

### Input Features
1. `age`: Integer (18-64 years)
2. `sex`: Binary encoded (0=Male, 1=Female)
3. `bmi`: Float (18.5-53.1 kg/m²)
4. `children`: Integer (0-5 dependents)
5. `smoker`: Binary encoded (0=No, 1=Yes)
6. `region`: Categorical encoded (0=NE, 1=NW, 2=SE, 3=SW)

### Output
- `charges`: Float (Predicted annual insurance contribution in USD)

## API Endpoints

### 1. Home Page
```
GET /
```
Returns the main web interface (index.html)

### 2. Make Prediction
```
POST /api/predict
Content-Type: application/json

Request Body:
{
    "age": 35,
    "sex": 0,
    "bmi": 27.5,
    "children": 2,
    "smoker": 0,
    "region": 1
}

Response:
{
    "success": true,
    "predicted_charges": 7890.45,
    "message": "Predicted insurance charge: $7890.45"
}
```

### 3. Get Dataset Statistics
```
GET /api/stats

Response:
{
    "success": true,
    "stats": {
        "total_records": 1338,
        "average_charge": 13270.42,
        "min_charge": 1121.87,
        "max_charge": 63770.43,
        "median_charge": 9382.03
    }
}
```

### 4. Get Feature Names
```
GET /api/features

Response:
{
    "success": true,
    "features": ["age", "sex", "bmi", "children", "smoker", "region"]
}
```

## Model Performance

After training, check the console output for model performance metrics:
- **Training R² Score**: Goodness of fit on training data
- **Test R² Score**: Generalization ability on unseen data

## Technologies Used

### Backend
- **Framework**: Flask 2.3.3
- **Machine Learning**: Scikit-learn 1.3.0
- **Data Processing**: Pandas 2.0.3, NumPy 1.24.3
- **Model Serialization**: joblib 1.3.1

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with gradients and animations
- **Vanilla JavaScript**: No external JS dependencies
- **Responsive Design**: Mobile-first approach

## Troubleshooting

### Issue: "Model file not found" error
**Solution**: Run `python train_model.py` first to train the model

### Issue: Port 5000 already in use
**Solution**: 
- Change the port in `app.py`: `app.run(port=5001)`
- Or kill the process using that port

### Issue: Module import errors
**Solution**: Ensure all packages are installed:
```bash
pip install --upgrade -r requirements.txt
```

### Issue: Predictions seem inaccurate
**Solution**: This is a statistical model trained on limited data. Predictions are estimates and should not be used for official insurance quotes.

## Future Enhancements

- [ ] Add more machine learning models (Random Forest, Gradient Boosting)
- [ ] Implement model comparison visualization
- [ ] Add feature importance analysis
- [ ] Deploy to cloud platforms (Heroku, AWS)
- [ ] Implement user-friendly download of results
- [ ] Add historical prediction tracking
- [ ] Implement authentication for user profiles

## Key Files Explained

### `train_model.py`
Trains the SVR model and saves:
- `insurance_model.pkl` - Trained model
- `scaler.pkl` - Feature scaler
- `feature_names.pkl` - Feature names in order

### `app.py`
Flask application containing:
- Route handlers for web interface and API
- Model loading and preprocessing
- Prediction logic
- Error handling

### `templates/index.html`
Frontend interface with:
- Prediction form
- Results display
- Dataset statistics
- Information section

### `static/css/style.css`
Responsive styling with:
- Mobile-first design
- Gradient backgrounds
- Smooth animations
- Accessible color contrast

### `static/js/script.js`
Frontend logic with:
- Form validation
- API communication
- Dynamic content updates
- Error handling

## Disclaimer

This prediction system is for educational and informational purposes only. The predicted values are estimates based on statistical modeling and should not be considered:
- Official insurance quotes
- Financial advice
- Medical recommendations
- Legal counsel

Always consult with licensed insurance professionals for accurate quotes and coverage options.

## Support & Contact

For issues, questions, or suggestions:
1. Check the troubleshooting section
2. Review the training data quality
3. Verify all requirements are installed
4. Check Flask application logs

## License

This project is provided as-is for educational purposes.

## Version History

- **v1.0** (2024): Initial release with SVR model and web interface

---

**Last Updated**: March 7, 2024
**Status**: ✅ Production Ready
