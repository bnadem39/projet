"""
FastAPI Application for Fraud Detection Risk Scoring
Production-ready REST API for real-time fraud risk predictions
"""

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict, Any
import sys
from pathlib import Path
import logging

# Add src to path to import modules
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from config import API_TITLE, API_DESCRIPTION, API_VERSION, API_HOST, API_PORT
from risk_scoring import RiskScorer

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ====================================================================
# PYDANTIC MODELS
# ====================================================================

class ClientData(BaseModel):
    """Input model for client data"""
    
    # Optional client identifier
    client_id: Optional[str] = Field(None, description="Unique client identifier")
    
    # Behavioral Features
    avg_delay_days: float = Field(..., ge=0, description="Average payment delay in days")
    payment_instability: float = Field(..., ge=0, le=1, description="Payment instability score (0-1)")
    credit_utilization: float = Field(..., ge=0, le=1, description="Credit utilization ratio (0-1)")
    
    # Transaction Features
    monthly_transaction_count: int = Field(..., ge=0, description="Number of transactions per month")
    transaction_amount_std: float = Field(..., ge=0, description="Standard deviation of transaction amounts")
    high_risk_country_transaction: int = Field(..., ge=0, le=1, description="Has high-risk country transaction (0 or 1)")
    unusual_night_transaction: int = Field(..., ge=0, le=1, description="Has unusual night transaction (0 or 1)")
    
    # Profile Change Features
    address_changed: int = Field(..., ge=0, le=1, description="Address changed recently (0 or 1)")
    phone_changed: int = Field(..., ge=0, le=1, description="Phone number changed recently (0 or 1)")
    email_changed: int = Field(..., ge=0, le=1, description="Email changed recently (0 or 1)")
    country_changed: int = Field(..., ge=0, le=1, description="Country changed recently (0 or 1)")
    income_change_percentage: float = Field(..., ge=0, description="Income change percentage")
    employment_changed: int = Field(..., ge=0, le=1, description="Employment changed recently (0 or 1)")
    
    class Config:
        schema_extra = {
            "example": {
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
        }


class RiskPrediction(BaseModel):
    """Output model for risk prediction"""
    
    client_id: Optional[str] = Field(None, description="Client identifier (if provided)")
    risk_probability: float = Field(..., description="Fraud risk probability (0 to 1)")
    risk_category: str = Field(..., description="Risk category: LOW, MEDIUM, or HIGH")
    risk_factors: List[str] = Field(..., description="Top contributing risk factors")
    
    class Config:
        schema_extra = {
            "example": {
                "client_id": "CLIENT_12345",
                "risk_probability": 0.8234,
                "risk_category": "HIGH",
                "risk_factors": ["payment_instability", "credit_utilization", "avg_delay_days"]
            }
        }


class BatchClientData(BaseModel):
    """Input model for batch predictions"""
    
    clients: List[ClientData] = Field(..., description="List of client data to score")
    
    class Config:
        schema_extra = {
            "example": {
                "clients": [
                    {
                        "client_id": "CLIENT_001",
                        "avg_delay_days": 2.5,
                        "payment_instability": 0.12,
                        # ... other features
                    },
                    {
                        "client_id": "CLIENT_002",
                        "avg_delay_days": 28.0,
                        "payment_instability": 0.75,
                        # ... other features
                    }
                ]
            }
        }


class HealthResponse(BaseModel):
    """Health check response"""
    
    status: str = Field(..., description="API status")
    model_loaded: bool = Field(..., description="Whether model is loaded")
    version: str = Field(..., description="API version")


# ====================================================================
# FASTAPI APPLICATION
# ====================================================================

app = FastAPI(
    title=API_TITLE,
    description=API_DESCRIPTION,
    version=API_VERSION,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global risk scorer instance
risk_scorer: Optional[RiskScorer] = None


# ====================================================================
# STARTUP EVENT
# ====================================================================

@app.on_event("startup")
async def startup_event():
    """Load model and scaler on startup"""
    global risk_scorer
    
    try:
        logger.info("Loading fraud detection model...")
        risk_scorer = RiskScorer()
        risk_scorer.load_model_and_scaler()
        logger.info("✓ Model loaded successfully - API ready to serve predictions")
    except Exception as e:
        logger.error(f"Failed to load model: {e}")
        logger.error("API will start but predictions will not be available")
        risk_scorer = None


# ====================================================================
# API ENDPOINTS
# ====================================================================

@app.get("/", tags=["Root"])
async def root():
    """Root endpoint"""
    return {
        "message": "Fraud Detection Risk Scoring API",
        "version": API_VERSION,
        "endpoints": {
            "health": "/health",
            "predict": "/predict",
            "batch_predict": "/predict/batch",
            "docs": "/docs"
        }
    }


@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """
    Health check endpoint
    
    Returns API status and model availability
    """
    return {
        "status": "healthy",
        "model_loaded": risk_scorer is not None and risk_scorer.is_loaded,
        "version": API_VERSION
    }


@app.post("/predict", response_model=RiskPrediction, tags=["Prediction"])
async def predict_risk(client_data: ClientData):
    """
    Predict fraud risk for a single client
    
    Returns:
    - risk_probability: Probability of fraud (0 to 1)
    - risk_category: LOW, MEDIUM, or HIGH
    - risk_factors: Top contributing factors
    
    Example request:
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
    """
    if risk_scorer is None or not risk_scorer.is_loaded:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model not loaded. Please check server logs."
        )
    
    try:
        # Convert Pydantic model to dict
        client_dict = client_data.dict()
        
        # Get prediction
        result = risk_scorer.calculate_global_risk(client_dict)
        
        logger.info(f"Prediction for {client_dict.get('client_id', 'unknown')}: "
                   f"{result['risk_category']} ({result['risk_probability']:.4f})")
        
        return result
    
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Prediction failed: {str(e)}"
        )


@app.post("/predict/batch", tags=["Prediction"])
async def batch_predict_risk(batch_data: BatchClientData):
    """
    Predict fraud risk for multiple clients in batch
    
    Returns list of predictions for each client
    """
    if risk_scorer is None or not risk_scorer.is_loaded:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model not loaded. Please check server logs."
        )
    
    try:
        # Convert Pydantic models to dicts
        clients_dicts = [client.dict() for client in batch_data.clients]
        
        # Get batch predictions
        results = risk_scorer.batch_score(clients_dicts)
        
        logger.info(f"Batch prediction completed for {len(results)} clients")
        
        return {
            "predictions": results,
            "total_clients": len(results)
        }
    
    except Exception as e:
        logger.error(f"Batch prediction error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Batch prediction failed: {str(e)}"
        )


# ====================================================================
# RUN APPLICATION
# ====================================================================

if __name__ == "__main__":
    import uvicorn
    
    logger.info(f"Starting Fraud Detection API on {API_HOST}:{API_PORT}")
    
    uvicorn.run(
        "app:app",
        host=API_HOST,
        port=API_PORT,
        reload=True,  # Enable auto-reload during development
        log_level="info"
    )
