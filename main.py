import os
import sys
import joblib
import pandas as pd
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Loan Lens API",
    description="ML-powered Loan Approval Prediction",
    version="1.0.0"
)

BASE_DIR = Path(__file__).parent

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load ML Model
logger.info("Loading ML model...")
try:
    model_path = BASE_DIR / "models" / "logistic_regression_model.pkl"
    scaler_path = BASE_DIR / "models" / "scaler.pkl"
    model = joblib.load(str(model_path))
    scaler = joblib.load(str(scaler_path))
    logger.info("Model loaded successfully")
except Exception as e:
    logger.error(f"Error loading model: {e}")
    model = None
    scaler = None

FEATURES = [
    "no_of_dependents", "education", "self_employed", "income_annum",
    "loan_amount", "loan_term", "cibil_score", "residential_assets_value",
    "commercial_assets_value", "luxury_assets_value", "bank_asset_value"
]

class LoanApplication(BaseModel):
    no_of_dependents: int
    education: str
    self_employed: str
    income_annum: float
    cibil_score: int
    loan_amount: float
    loan_term: int
    residential_assets_value: float
    commercial_assets_value: float
    luxury_assets_value: float
    bank_asset_value: float

# API Endpoint
@app.post("/api")
async def predict_loan(data: LoanApplication):
    """Predict loan approval based on applicant information"""
    try:
        if model is None or scaler is None:
            return {
                "status": "error",
                "prediction": "Error",
                "probabilities": "Model not available"
            }
        
        education_encoded = 1 if data.education == "Graduate" else 0
        self_employed_encoded = 1 if data.self_employed == "Yes" else 0
        
        applicant = pd.DataFrame([{
            "no_of_dependents": data.no_of_dependents,
            "education": education_encoded,
            "self_employed": self_employed_encoded,
            "income_annum": data.income_annum,
            "loan_amount": data.loan_amount,
            "loan_term": data.loan_term,
            "cibil_score": data.cibil_score,
            "residential_assets_value": data.residential_assets_value,
            "commercial_assets_value": data.commercial_assets_value,
            "luxury_assets_value": data.luxury_assets_value,
            "bank_asset_value": data.bank_asset_value
        }])
        
        applicant = applicant[FEATURES]
        applicant_scaled = scaler.transform(applicant)
        probabilities = model.predict_proba(applicant_scaled)[0]
        
        approval_probability = probabilities[1] * 100
        rejection_probability = probabilities[0] * 100
        status = "Approved" if approval_probability > 50 else "Rejected"
        
        return {
            "status": "success",
            "prediction": status,
            "probabilities": f"Approval Probability: {approval_probability:.2f}%\nRejection Probability: {rejection_probability:.2f}%"
        }
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        return {
            "status": "error",
            "prediction": "Error",
            "probabilities": str(e)
        }

# Health Check
@app.get("/health")
async def health():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "model_loaded": model is not None,
        "message": "Loan Lens API is running"
    }

# Serve Frontend
@app.get("/", response_class=HTMLResponse)
async def root():
    """Serve index.html"""
    try:
        index_path = BASE_DIR / "index.html"
        if index_path.exists():
            with open(index_path, "r", encoding="utf-8") as f:
                return f.read()
    except Exception as e:
        logger.error(f"Error reading index.html: {e}")
    
    return "<h1>Loan Lens API</h1><p>Use /api for predictions</p>"

# Catch-all route
@app.get("/{full_path:path}", response_class=HTMLResponse)
async def catch_all(full_path: str):
    """Serve files or return index.html for SPA routing"""
    try:
        file_path = BASE_DIR / full_path
        if file_path.exists() and file_path.is_file():
            return FileResponse(str(file_path))
    except Exception as e:
        logger.debug(f"Error serving {full_path}: {e}")
    
    # Return index.html for any unmatched routes
    try:
        index_path = BASE_DIR / "index.html"
        if index_path.exists():
            with open(index_path, "r", encoding="utf-8") as f:
                return f.read()
    except Exception as e:
        logger.error(f"Error reading index.html: {e}")
    
    return "<h1>404 - Not Found</h1>"

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    logger.info(f"Starting server on port {port}")
    uvicorn.run(app, host="0.0.0.0", port=port)
