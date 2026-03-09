# 🚀 QUICK START GUIDE

## Insurance Charge Prediction System

### ⚡ Get Running in 3 Steps (Windows)

#### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

#### Step 2: Train the Model (One-Time Only)
```bash
double-click: train.bat
```
OR
```bash
python train_model.py
```

#### Step 3: Run the App
```bash
double-click: run.bat
```
OR
```bash
python app.py
```

**Then open your browser to: http://127.0.0.1:5000**

---

### ⚡ Get Running in 3 Steps (Linux/Mac)

#### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

#### Step 2: Train the Model (One-Time Only)
```bash
bash train.sh
```
OR
```bash
python3 train_model.py
```

#### Step 3: Run the App
```bash
bash run.sh
```
OR
```bash
python3 app.py
```

**Then open your browser to: http://127.0.0.1:5000**

---

## 📋 What You Get

A beautiful web application where you can:
1. ✅ Enter your personal information
2. ✅ Click "Predict Charges"
3. ✅ Get instant insurance cost estimate
4. ✅ See dataset statistics

---

## 🎯 Form Fields to Fill

| Field | Example | Notes |
|-------|---------|-------|
| Age | 35 | Years old |
| Sex | Male/Female | Select from dropdown |
| BMI | 27.5 | Body Mass Index (kg/m²) |
| Children | 2 | Number of dependents |
| Smoker | Yes/No | Select from dropdown |
| Region | Northeast | Select from dropdown |

---

## 📊 What You'll See

**Prediction Result:**
```
Predicted Annual Insurance Charge
$7,890.45
```

**Dataset Statistics:**
- Total Records: 1,338
- Average Charge: $13,270.42
- Min Charge: $1,121.87
- Max Charge: $63,770.43
- Median Charge: $9,382.03

---

## ⚠️ Common Issues & Fixes

| Problem | Solution |
|---------|----------|
| "Model file not found" | Run `train.bat` or `python train_model.py` |
| Port 5000 already in use | Edit `app.py`, change `port=5000` to `port=5001` |
| Module not found errors | Run `pip install -r requirements.txt` again |
| Python not found | Install Python and add to PATH |

---

## 🔧 System Requirements

✓ Python 3.7+  
✓ 100 MB disk space  
✓ Modern web browser  
✓ Internet NOT required (runs locally)

---

## 📁 Files Created

```
INSURANCE_PREDICTION/
├── app.py (Flask server)
├── train_model.py (ML training)
├── requirements.txt (Dependencies)
├── run.bat / run.sh (Start app)
├── train.bat / train.sh (Train model)
├── README.md (Full docs)
├── SETUP_SUMMARY.txt (Setup guide)
├── BUILD_CHECKLIST.md (Build summary)
├── clean insuranse.csv (Training data)
├── templates/index.html (Web page)
└── static/
    ├── css/style.css (Styling)
    └── js/script.js (Frontend)
```

---

## 💡 Key Features

✨ **Smart Predictions** - ML model trained on insurance data  
📊 **Statistics** - View dataset insights  
📱 **Responsive** - Works on phone, tablet, desktop  
⚡ **Fast** - Instant results  
🎨 **Beautiful UI** - Modern design with animations  
🔒 **Safe** - Local only, no data sharing  

---

## 🎓 How It Works

Your input data → Scaled & normalized → ML model → Prediction

The system uses **Support Vector Regression (SVR)** - a powerful ML algorithm trained on 1,338 real insurance records to predict charges accurately.

---

## 📞 Need Help?

1. Check **README.md** - Comprehensive guide
2. Check **SETUP_SUMMARY.txt** - Setup instructions
3. Check **BUILD_CHECKLIST.md** - What's included

---

## ✅ Verification Checklist

After setup, verify:
- [ ] Python installed (`python --version`)
- [ ] Dependencies installed (`pip list | grep -i flask`)
- [ ] Model trained (check for `insurance_model.pkl`)
- [ ] App running (`python app.py` shows no errors)
- [ ] Browser loads (http://127.0.0.1:5000 works)
- [ ] Form loads correctly
- [ ] Statistics display
- [ ] Prediction works with test data

---

**Status**: ✅ Ready to Use!

**Next Step**: Run `train.bat` (or `bash train.sh`), then `run.bat` (or `bash run.sh`)

Enjoy! 🎉
