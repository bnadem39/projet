# 🛡️ Fraud Detection System — Production-Ready Global Risk Model

A clean, modular, production-ready fraud detection system with unified global risk scoring.

## 📋 Table of Contents

- [System Architecture](#system-architecture)
- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Model Performance](#model-performance)
- [Design Decisions](#design-decisions)

---

## 🏗️ System Architecture

### Layered Architecture

```
┌─────────────────────────────────────────────────────────┐
│              PRESENTATION LAYER (FastAPI)               │
│  REST API for real-time fraud risk predictions          │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│            BUSINESS LOGIC LAYER                          │
│  Risk Scoring Engine (Unified Global Model)             │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│            DATA PROCESSING LAYER                         │
│  Feature Engineering & Transformation                    │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│            DATA ACCESS LAYER                             │
│  Data Loading & Validation                               │
└─────────────────────────────────────────────────────────┘
```

### Key Design Principles

- **Separation of Concerns**: Each module has one clear responsibility
- **Reusability**: Feature engineering reused for training and inference
- **Modularity**: Independent modules that can be tested separately
- **Configuration Management**: Centralized config for easy maintenance
- **Scalability**: Clean structure allows easy feature additions

---

## ✨ Features

### 🎯 Unified Global Risk Model

- **Single Risk Score**: One probability (0 to 1) representing fraud risk
- **Risk Categories**: LOW / MEDIUM / HIGH classification
- **No LLM**: Pure machine learning with RandomForest
- **Production-Ready**: Fast inference, < 100ms per prediction

### 📊 Feature Categories

1. **Behavioral Features**
   - Payment delay patterns
   - Payment instability
   - Credit utilization

2. **Transaction Features**
   - Transaction frequency
   - Amount volatility
   - High-risk country flags
   - Unusual timing patterns

3. **Profile Change Features**
   - Address changes
   - Contact information changes
   - Income changes
   - Employment changes

### 🚀 API Features

- RESTful endpoint for real-time predictions
- Batch prediction support
- Comprehensive input validation
- Automatic model loading
- Interactive API documentation (Swagger UI)

---

## 📁 Project Structure

```
fraud_detection_project/
│
├── data/
│   └── synthetic_dataset.json          # 3000 synthetic client records
│
├── models/
│   ├── global_risk_model.pkl           # Trained RandomForest model
│   ├── scaler.pkl                      # Fitted feature scaler
│   ├── confusion_matrix.png            # Evaluation visualization
│   ├── roc_curve.png                   # ROC curve plot
│   └── feature_importance.png          # Feature importance plot
│
├── src/
│   ├── config.py                       # Central configuration
│   ├── data_loader.py                  # Data loading & validation
│   ├── feature_engineering.py          # Feature transformation
│   ├── model_training.py               # Model training pipeline
│   ├── evaluation.py                   # Performance evaluation
│   └── risk_scoring.py                 # Production risk scoring
│
├── api/
│   └── app.py                          # FastAPI application
│
├── notebooks/                          # Jupyter notebooks (optional)
│
├── generate_data.py                    # Dataset generation script
├── requirements.txt                    # Python dependencies
└── README.md                           # This file
```

### Module Responsibilities

| Module | Purpose |
|--------|---------|
| **config.py** | Central configuration: paths, thresholds, feature names, model params |
| **data_loader.py** | Load and validate JSON dataset, return clean DataFrames |
| **feature_engineering.py** | Transform raw features, handle missing values, normalize |
| **model_training.py** | Train RandomForest, save model |
| **evaluation.py** | Calculate metrics (accuracy, precision, recall, F1, ROC-AUC) |
| **risk_scoring.py** | Load model, predict probability, classify risk category |
| **app.py** | FastAPI REST API for real-time predictions |

---

## 🔧 Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Step 1: Clone or Navigate to Project

```powershell
cd C:\Users\htc12\Desktop\projet
```

### Step 2: Create Virtual Environment (Recommended)

```powershell
# Create virtual environment
python -m venv venv

# Activate (PowerShell)
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1

# Or activate (Command Prompt)
venv\Scripts\activate.bat
```

### Step 3: Install Dependencies

```powershell
pip install -r requirements.txt
```

---

## 🚀 Usage

### Training Pipeline

#### Step 1: Generate Synthetic Dataset (Already Done)

```powershell
py generate_data.py
```

**Output**: `data/synthetic_dataset.json` with 3000 records

#### Step 2: Train Model

```powershell
py src/model_training.py
```

**Output**:
- `models/global_risk_model.pkl`
- `models/scaler.pkl`
- Feature importance report

#### Step 3: Evaluate Model

```powershell
py src/evaluation.py
```

**Output**:
- Accuracy, Precision, Recall, F1-Score, ROC-AUC
- Confusion matrix visualization
- ROC curve plot
- Feature importance plot

### Inference Pipeline

#### Test Risk Scoring

```powershell
py src/risk_scoring.py
```

**Output**: Example predictions for low-risk and high-risk clients

### API Deployment

#### Start FastAPI Server

```powershell
py api/app.py
```

**Server runs at**: `http://localhost:8000`

#### Interactive API Documentation

Open in browser:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

---

## 🌐 API Documentation

### Endpoint: POST /predict

Predict fraud risk for a single client.

**Request Body:**

```json
{
  "client_id": "CLIENT_12345",
  "avg_delay_days": 15.5,
  "payment_instability": 0.45,
  "credit_utilization": 0.78,
  "monthly_transaction_count": 32,
  "transaction_amount_std": 850.0,
  "high_risk_country_transaction": 1,
  "unusual_night_transaction": 1,
  "address_changed": 1,
  "phone_changed": 0,
  "email_changed": 1,
  "country_changed": 0,
  "income_change_percentage": 75.0,
  "employment_changed": 0
}
```

**Response:**

```json
{
  "client_id": "CLIENT_12345",
  "risk_probability": 0.8234,
  "risk_category": "HIGH",
  "risk_factors": [
    "payment_instability",
    "credit_utilization",
    "avg_delay_days"
  ]
}
```

### Example cURL Request

```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "client_id": "CLIENT_12345",
    "avg_delay_days": 15.5,
    "payment_instability": 0.45,
    "credit_utilization": 0.78,
    "monthly_transaction_count": 32,
    "transaction_amount_std": 850.0,
    "high_risk_country_transaction": 1,
    "unusual_night_transaction": 1,
    "address_changed": 1,
    "phone_changed": 0,
    "email_changed": 1,
    "country_changed": 0,
    "income_change_percentage": 75.0,
    "employment_changed": 0
  }'
```

### Example Python Request

```python
import requests

client_data = {
    "client_id": "CLIENT_12345",
    "avg_delay_days": 15.5,
    "payment_instability": 0.45,
    "credit_utilization": 0.78,
    "monthly_transaction_count": 32,
    "transaction_amount_std": 850.0,
    "high_risk_country_transaction": 1,
    "unusual_night_transaction": 1,
    "address_changed": 1,
    "phone_changed": 0,
    "email_changed": 1,
    "country_changed": 0,
    "income_change_percentage": 75.0,
    "employment_changed": 0
}

response = requests.post(
    "http://localhost:8000/predict",
    json=client_data
)

result = response.json()
print(f"Risk: {result['risk_category']} ({result['risk_probability']:.2%})")
```

### Risk Category Thresholds

| Risk Category | Probability Range | Action |
|--------------|-------------------|--------|
| **LOW** | < 0.40 | ✅ Approve automatically |
| **MEDIUM** | 0.40 - 0.75 | ⚠️ Manual review |
| **HIGH** | > 0.75 | 🚫 Reject or intensive review |

---

## 📈 Model Performance

### Expected Performance Metrics

Based on the synthetic dataset with 75/25 class distribution:

| Metric | Expected Value | Description |
|--------|---------------|-------------|
| **Accuracy** | ~95%+ | Overall correct predictions |
| **Precision** | ~90%+ | Of predicted frauds, % that are actual frauds |
| **Recall** | ~85%+ | Of actual frauds, % that are detected |
| **F1-Score** | ~87%+ | Harmonic mean of precision and recall |
| **ROC-AUC** | ~97%+ | Model's ability to distinguish classes |

### Feature Importance

Top contributing features (typical):

1. **payment_instability** — Unstable payment patterns strong fraud indicator
2. **credit_utilization** — High utilization correlates with risk
3. **avg_delay_days** — Payment delays signal financial stress
4. **transaction_amount_std** — High variance indicates unusual behavior
5. **address_changed** — Profile changes often precede fraud

---

## 🧠 Design Decisions

### Why RandomForest?

✅ **Robust to outliers**: Handles extreme values naturally  
✅ **Feature importance**: Built-in interpretability  
✅ **No feature scaling required**: Tree-based (but we normalize for consistency)  
✅ **Handles non-linear relationships**: Captures complex patterns  
✅ **Fast inference**: Suitable for real-time API  
✅ **Class imbalance handling**: Built-in `class_weight` parameter

### Why Single Global Model?

✅ **Simplicity**: Easier to maintain and deploy  
✅ **Consistency**: Single source of truth for risk  
✅ **Performance**: Avoids complexity of ensemble aggregation  
✅ **Explainability**: One model to interpret

### Why StandardScaler?

✅ **Normalization**: Puts all features on same scale  
✅ **Improved convergence**: Helps with certain algorithms  
✅ **Consistency**: Same transformation for training and inference

### Why Separate Feature Engineering Module?

✅ **Reusability**: Same code for training and inference  
✅ **Testability**: Can unit test transformations  
✅ **Maintainability**: Single place to update feature logic

### Data Flow Design

**Training**: Raw Data → Loader → Feature Engineering (fit + transform) → Model Training → Save Model  
**Inference**: Client Data → Feature Engineering (transform) → Risk Scoring → API Response

This ensures consistency between training and production.

---

## 🔍 Model Explainability

### Feature Importance

Run evaluation to see which features contribute most:

```powershell
py src/evaluation.py
```

Outputs:
- Feature importance values
- Visualization saved to `models/feature_importance.png`

### SHAP Integration (Optional)

For advanced explainability, SHAP is included in requirements:

```python
import shap
from src.model_training import ModelTrainer
from src.data_loader import load_dataset

# Load trained model
trainer = ModelTrainer()
trainer.load_model()

# Load data
df = load_dataset()

# Create SHAP explainer
explainer = shap.TreeExplainer(trainer.model)
shap_values = explainer.shap_values(X_test)

# Visualize
shap.summary_plot(shap_values, X_test)
```

---

## 🧪 Testing

### Unit Testing (Recommended)

Create `tests/` directory and add:

```python
# tests/test_risk_scoring.py
from src.risk_scoring import RiskScorer

def test_low_risk_client():
    scorer = RiskScorer()
    scorer.load_model_and_scaler()
    
    low_risk = {
        "avg_delay_days": 2.0,
        "payment_instability": 0.10,
        "credit_utilization": 0.30,
        # ... other features
    }
    
    result = scorer.calculate_global_risk(low_risk)
    assert result['risk_category'] == 'LOW'
    assert result['risk_probability'] < 0.40
```

Run with pytest:

```powershell
pip install pytest
pytest tests/
```

---

## 📝 Next Steps

### Production Enhancements

1. **Database Integration**: Replace JSON with PostgreSQL/MongoDB
2. **Authentication**: Add API key or OAuth2 authentication
3. **Rate Limiting**: Prevent API abuse
4. **Logging**: Structured logging to ELK stack
5. **Monitoring**: Prometheus + Grafana for metrics
6. **CI/CD**: GitHub Actions for automated testing and deployment
7. **Model Versioning**: MLflow for experiment tracking
8. **A/B Testing**: Test model improvements in production

### Model Improvements

1. **Hyperparameter Tuning**: GridSearchCV or Optuna
2. **Feature Engineering**: Create interaction features
3. **Model Comparison**: Try XGBoost, LightGBM
4. **Threshold Optimization**: Adjust risk thresholds based on business cost
5. **Regular Retraining**: Schedule monthly model updates

---

## 📊 Quick Start Summary

```powershell
# 1. Install dependencies
pip install -r requirements.txt

# 2. Train model (if not already trained)
py src/model_training.py

# 3. Evaluate model
py src/evaluation.py

# 4. Start API
py api/app.py

# 5. Test API (in browser)
# Navigate to: http://localhost:8000/docs
```

---

## 🤝 Contributing

This is a production-ready template. To extend:

1. Add new features to `config.FEATURE_COLUMNS`
2. Update `generate_data.py` to include new features
3. Retrain model
4. Update API input validation in `api/app.py`

---

## 📄 License

This project is for educational and commercial use.

---

## 👤 Author

Senior Machine Learning Engineer — Fraud Detection Specialist

**Built with**: Python, scikit-learn, FastAPI, Clean Architecture principles

---

## 🎯 Summary

This fraud detection system provides:

✅ Clean, modular, production-ready code  
✅ Unified global risk model (single probability)  
✅ Professional software engineering practices  
✅ REST API for real-time predictions  
✅ Comprehensive evaluation metrics  
✅ Feature importance and explainability  
✅ Scalable architecture for future enhancements

**Ready for production deployment!** 🚀
