"""
Loan Lens - Main Application Server
Serves both FastAPI backend and static frontend
"""
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import joblib
import pandas as pd
from pathlib import Path

app = FastAPI(title="Loan Lens API", version="1.0.0")
BASE_DIR = Path(__file__).parent

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load Model and Scaler
try:
    model = joblib.load(str(BASE_DIR / "models" / "logistic_regression_model.pkl"))
    scaler = joblib.load(str(BASE_DIR / "models" / "scaler.pkl"))
    print("✓ Model and scaler loaded successfully")
except Exception as e:
    print(f"✗ Error loading model: {e}")
    model = None
    scaler = None

# Feature list
FEATURES = [
    "no_of_dependents", "education", "self_employed", "income_annum",
    "loan_amount", "loan_term", "cibil_score", "residential_assets_value",
    "commercial_assets_value", "luxury_assets_value", "bank_asset_value"
]

# Pydantic Schema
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

# Prediction Endpoint
@app.post("/api")
def predict_loan(data: LoanApplication):
    """Predict loan approval"""
    try:
        if model is None or scaler is None:
            return {
                "status": "error",
                "prediction": "Error",
                "probabilities": "Model not available"
            }
        
        # Encode categorical variables
        education_encoded = 1 if data.education == "Graduate" else 0
        self_employed_encoded = 1 if data.self_employed == "Yes" else 0
        
        # Create DataFrame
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
        
        # Ensure feature order
        applicant = applicant[FEATURES]
        
        # Scale and predict
        applicant_scaled = scaler.transform(applicant)
        probabilities = model.predict_proba(applicant_scaled)[0]
        
        approval_probability = probabilities[1] * 100
        rejection_probability = probabilities[0] * 100
        
        # Probability-based decision
        status = "Approved" if approval_probability > 50 else "Rejected"
        
        return {
            "status": "success",
            "prediction": status,
            "probabilities": f"Approval Probability: {approval_probability:.2f}%\nRejection Probability: {rejection_probability:.2f}%"
        }
    
    except Exception as e:
        print(f"Prediction error: {e}")
        return {
            "status": "error",
            "prediction": "Error",
            "probabilities": str(e)
        }

# Health Check
@app.get("/health")
def health():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "message": "Loan Lens API is running",
        "model_loaded": model is not None and scaler is not None
    }

# Serve Frontend
@app.get("/")
def root():
    """Serve index.html"""
    index_path = BASE_DIR / "index.html"
    if index_path.exists():
        return FileResponse(str(index_path), media_type="text/html")
    return {
        "status": "healthy",
        "message": "Loan Lens API running - Use /api for predictions"
    }

# Catch-all for SPA routing
@app.get("/{full_path:path}")
def serve_files(full_path: str):
    """Serve static files or index.html for SPA routing"""
    # Try to serve the file
    file_path = BASE_DIR / full_path
    if file_path.exists() and file_path.is_file():
        return FileResponse(str(file_path))
    
    # Return index.html for any other routes
    index_path = BASE_DIR / "index.html"
    if index_path.exists():
        return FileResponse(str(index_path), media_type="text/html")
    
    return {"error": "Not found"}

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port, log_level="info")
