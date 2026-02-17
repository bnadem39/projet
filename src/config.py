"""
Configuration Module
Centralized configuration for the fraud detection system
"""

from pathlib import Path
from typing import List
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ====================================================================
# PROJECT PATHS
# ====================================================================

PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
MODELS_DIR = PROJECT_ROOT / "models"

DATASET_PATH = DATA_DIR / "synthetic_dataset.json"
MODEL_PATH = MODELS_DIR / "global_risk_model.pkl"
SCALER_PATH = MODELS_DIR / "scaler.pkl"

# ====================================================================
# FEATURE CONFIGURATION
# ====================================================================

# All features used for training (excluding client_id and label)
FEATURE_COLUMNS: List[str] = [
    # Behavioral Features
    "avg_delay_days",
    "payment_instability",
    "credit_utilization",
    
    # Transaction Features
    "monthly_transaction_count",
    "transaction_amount_std",
    "high_risk_country_transaction",
    "unusual_night_transaction",
    
    # Profile Change Features
    "address_changed",
    "phone_changed",
    "email_changed",
    "country_changed",
    "income_change_percentage",
    "employment_changed",
]

TARGET_COLUMN: str = "label"
ID_COLUMN: str = "client_id"

# ====================================================================
# MODEL CONFIGURATION
# ====================================================================

# Model hyperparameters
MODEL_PARAMS = {
    "n_estimators": 200,
    "max_depth": 15,
    "min_samples_split": 10,
    "min_samples_leaf": 5,
    "random_state": 42,
    "n_jobs": -1,
    "class_weight": "balanced"
}

# Train-test split ratio
TEST_SIZE: float = 0.2
RANDOM_STATE: int = 42

# ====================================================================
# RISK SCORING CONFIGURATION
# ====================================================================

# Risk category thresholds
RISK_THRESHOLDS = {
    "HIGH": 0.75,
    "MEDIUM": 0.40,
    "LOW": 0.0
}

# ====================================================================
# API CONFIGURATION
# ====================================================================

API_TITLE = "Fraud Detection Risk Scoring API"
API_DESCRIPTION = "Unified global risk model for fraud detection"
API_VERSION = "1.0.0"
API_HOST = "0.0.0.0"
API_PORT = 8000

# ====================================================================
# FEATURE ENGINEERING CONFIGURATION
# ====================================================================

# Features to normalize (continuous numerical features)
FEATURES_TO_NORMALIZE: List[str] = [
    "avg_delay_days",
    "payment_instability",
    "credit_utilization",
    "monthly_transaction_count",
    "transaction_amount_std",
    "income_change_percentage",
]

# Binary features (no normalization needed)
BINARY_FEATURES: List[str] = [
    "high_risk_country_transaction",
    "unusual_night_transaction",
    "address_changed",
    "phone_changed",
    "email_changed",
    "country_changed",
    "employment_changed",
]

# ====================================================================
# LOGGING CONFIGURATION
# ====================================================================

LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_LEVEL = "INFO"

# ====================================================================
# LLM CONFIGURATION
# ====================================================================

# Provider: "openai" or "huggingface"
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "openai")

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
OPENAI_MAX_TOKENS = int(os.getenv("OPENAI_MAX_TOKENS", "2000"))
OPENAI_TEMPERATURE = float(os.getenv("OPENAI_TEMPERATURE", "0.7"))

# HuggingFace Configuration
HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY", "")
HUGGINGFACE_MODEL = os.getenv("HUGGINGFACE_MODEL", "mistralai/Mistral-7B-Instruct-v0.2")
HUGGINGFACE_MAX_TOKENS = int(os.getenv("HUGGINGFACE_MAX_TOKENS", "2000"))
HUGGINGFACE_TEMPERATURE = float(os.getenv("HUGGINGFACE_TEMPERATURE", "0.7"))

# API Retry
API_MAX_RETRIES = int(os.getenv("API_MAX_RETRIES", "3"))
API_RETRY_DELAY = int(os.getenv("API_RETRY_DELAY", "2"))

# System Prompt
SYSTEM_PROMPT = """Vous êtes un analyste expert en risque bancaire et détection de fraude.

Votre rôle:
- Analyser les profils de risque clients
- Identifier les patterns et connexions entre indicateurs
- Fournir une analyse narrative claire et professionnelle
- Quantifier et contextualiser les risques
- Proposer des recommandations concrètes
- Nuancer vos conclusions avec le niveau de confiance approprié

Votre analyse sera utilisée par le comité de risque pour les décisions de crédit."""
