
import logging
from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

# ============================================================
# LOGGING CONFIGURATION
# ============================================================

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ============================================================
# ENVIRONMENT SETUP
# ============================================================

app = FastAPI(
    title="Loan Lens API",
    description="ML-powered Loan Approval Prediction",
    version="1.0.0"
)

# Get the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# ============================================================
# CORS CONFIGURATION
# ============================================================

origins = [
    "https://loan-lens-sage.vercel.app",
    "https://loan-lens-0jbw.onrender.com",
    "https://loan-lens-vkb3.onrender.com",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:5500",
    "http://localhost:7860",
    "http://127.0.0.1:7860"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================
# LOAD TRAINED MODEL AND SCALER
# ============================================================

logger.info("Loading ML model and scaler...")

try:
    model_path = BASE_DIR / "models" / "logistic_regression_model.pkl"
    scaler_path = BASE_DIR / "models" / "scaler.pkl"

    if not model_path.exists():
        raise FileNotFoundError(f"Model not found: {model_path}")

    if not scaler_path.exists():
        raise FileNotFoundError(f"Scaler not found: {scaler_path}")

    model = joblib.load(model_path)
    scaler = joblib.load(scaler_path)

    logger.info("Model and scaler loaded successfully")

except Exception as e:
    logger.exception("Error loading model")
    model = None
    scaler = None

# ============================================================
# FEATURE LIST
# ============================================================

FEATURES = [
    "no_of_dependents",
    "education",
    "self_employed",
    "income_annum",
    "loan_amount",
    "loan_term",
    "cibil_score",
    "residential_assets_value",
    "commercial_assets_value",
    "luxury_assets_value",
    "bank_asset_value"
]

# ============================================================
# PYDANTIC SCHEMA
# ============================================================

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

# ============================================================
# FRONTEND ROUTE
# ============================================================

@app.get("/", include_in_schema=False)
def serve_frontend():
    index_path = BASE_DIR / "index.html"

    if not index_path.exists():
        logger.error("Frontend index.html not found")

        return {
            "status": "error",
            "message": "Frontend index.html not found"
        }

    return FileResponse(index_path)

# ============================================================
# PREDICTION ENDPOINT
# ============================================================

@app.post("/api/predict")
async def predict_loan(data: LoanApplication):
    """
    Predict loan approval based on applicant information.
    """

    try:
        logger.info("Received loan prediction request")

        # Check if model is loaded
        if model is None or scaler is None:
            return {
                "status": "error",
                "prediction": "Error",
                "probabilities": "Model not available"
            }

        # Encode categorical variables
        education_encoded = (
            1 if data.education == "Graduate" else 0
        )

        self_employed_encoded = (
            1 if data.self_employed == "Yes" else 0
        )

        # Create applicant DataFrame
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

        # Ensure correct feature order
        applicant = applicant[FEATURES]

        # Scale input data
        applicant_scaled = scaler.transform(applicant)

        # Make prediction
        probabilities = model.predict_proba(applicant_scaled)[0]

        approval_probability = probabilities[1] * 100
        rejection_probability = probabilities[0] * 100

        # Determine final status
        status = (
            "Approved"
            if approval_probability > 50
            else "Rejected"
        )

        logger.info(f"Prediction completed: {status}")

        return {
            "status": "success",
            "prediction": status,
            "probabilities": (
                f"Approval Probability: {approval_probability:.2f}%\n"
                f"Rejection Probability: {rejection_probability:.2f}%"
            )
        }

    except Exception as e:
        logger.exception("Prediction error")

        return {
            "status": "error",
            "prediction": "Error",
            "probabilities": str(e)
        }

# ============================================================
# HEALTH CHECK ENDPOINT
# ============================================================

@app.get("/health")
async def health():
    """
    Check API and model status.
    """

    return {
        "status": "healthy",
        "message": "Loan Lens API is running",
        "model_loaded": model is not None and scaler is not None
    }

# ============================================================
# API ROOT INFORMATION
# ============================================================

@app.get("/api")
async def api_info():
    return {
        "message": "Loan Lens API is running",
        "prediction_endpoint": "/api/predict",
        "method": "POST"
    }
