# Loan Lens - Deployment Guide (Render)

## Overview

This guide provides step-by-step instructions to deploy **Loan Lens** to Render.

---

## Prerequisites

- A [Render account](https://render.com) (Sign up for free)
- Git repository with all code committed
- Project files including:
  - `api/index.py` (FastAPI backend)
  - `models/logistic_regression_model.pkl` (Trained model)
  - `models/scaler.pkl` (Feature scaler)
  - `requirements.txt` (Dependencies)
  - `Procfile` (Render start command)

---

## Step 1: Verify All Files Are Committed to Git

Ensure all required files are in your Git repository:

```bash
git add .
git commit -m "Deployment configuration for Render"
git push origin main
```

**Files that must be in your repository:**
- ✅ `api/index.py` - FastAPI application
- ✅ `models/logistic_regression_model.pkl` - Trained model
- ✅ `models/scaler.pkl` - Scaler for feature normalization
- ✅ `requirements.txt` - Python dependencies (updated)
- ✅ `Procfile` - Render start command (newly created)
- ✅ `config.py` - Feature configuration
- ✅ `README.md` - Project documentation

**Files to NOT commit** (should be in `.gitignore`):
- `.env` (local environment variables)
- `.venv/` (virtual environment)
- `__pycache__/` (Python cache)
- `.DS_Store` (macOS specific)

---

## Step 2: Create a Web Service on Render

1. **Login to Render**: https://render.com/dashboard

2. **Create New Service**:
   - Click **"New +"** → Select **"Web Service"**

3. **Connect Your Repository**:
   - Select your GitHub repository containing Loan Lens
   - If not connected, authorize GitHub first

4. **Configure the Service**:

   | Setting | Value |
   |---------|-------|
   | **Name** | `loan-lens` (or your preferred name) |
   | **Environment** | `Python 3` |
   | **Build Command** | `pip install -r requirements.txt` |
   | **Start Command** | `uvicorn api.index:app --host 0.0.0.0 --port $PORT` |
   | **Plan** | Free (or Paid for better performance) |
   | **Region** | Select closest to your users |

   > **Note**: The `Procfile` we created handles the start command. You can also use the command above directly.

5. **Environment Variables** (Optional):
   - Add any environment variables if needed
   - Example: `NEXT_PUBLIC_API_URL=https://your-render-deployment.onrender.com/api`

6. **Click "Create Web Service"**

---

## Step 3: Monitor Deployment

Render will automatically:

1. ✅ Clone your repository
2. ✅ Install dependencies from `requirements.txt`
3. ✅ Build the application
4. ✅ Start the FastAPI server using `Procfile`

**Check the deployment logs**:
- The "Logs" section shows build and runtime output
- Look for: `✓ Model and scaler loaded successfully`
- If you see errors, check the logs for specific issues

---

## Step 4: Test Your Deployment

Once deployment is complete, you'll get a public URL like:
```
https://loan-lens-0jbw.onrender.com
```

### Test Health Check Endpoint:

```bash
curl https://your-render-url.onrender.com/
```

Expected response:
```json
{
  "status": "healthy",
  "message": "Loan Lens API is running",
  "model_loaded": true
}
```

### Test Prediction Endpoint:

```bash
curl -X POST https://your-render-url.onrender.com/api \
  -H "Content-Type: application/json" \
  -d '{
    "no_of_dependents": 2,
    "education": "Graduate",
    "self_employed": "No",
    "income_annum": 500000,
    "cibil_score": 750,
    "loan_amount": 500000,
    "loan_term": 5,
    "residential_assets_value": 1000000,
    "commercial_assets_value": 500000,
    "luxury_assets_value": 100000,
    "bank_asset_value": 50000
  }'
```

Expected response:
```json
{
  "status": "success",
  "prediction": "Approved",
  "probabilities": "Approval Probability: 85.42%\nRejection Probability: 14.58%"
}
```

---

## Troubleshooting Guide

### ❌ Error: "Model not found"

**Cause**: Model files not uploaded to Render

**Solution**:
1. Verify `models/logistic_regression_model.pkl` exists
2. Check if `.gitignore` prevents model files upload
3. Commit: `git add models/*.pkl && git commit -m "Add model files"`

### ❌ Error: "Port already in use"

**Cause**: Application not binding to `$PORT` variable

**Solution**:
Ensure `Procfile` has:
```
web: uvicorn api.index:app --host 0.0.0.0 --port $PORT
```

### ❌ Error: "Module not found"

**Cause**: Missing dependencies in `requirements.txt`

**Solution**:
1. Update `requirements.txt`: `pip freeze > requirements.txt`
2. Commit and push to trigger rebuild
3. Render will reinstall dependencies

### ❌ Error: "CORS origin not allowed"

**Cause**: Frontend URL not in allowed origins

**Solution**:
Update `api/index.py` lines 20-28 to include frontend URL and redeploy.

---

## Production Best Practices

1. **Environment Variables** - Use Render's env vars for sensitive data
2. **Health Checks** - Monitor the `/health` endpoint
3. **Performance** - Use Paid Plan for better performance
4. **Monitoring** - Check logs regularly
5. **Updates** - Push changes to auto-redeploy

---

## Summary of Changes

| File | Change |
|------|--------|
| `Procfile` | Created - Render start command |
| `requirements.txt` | Updated - Added dependencies |
| `api/index.py` | Enhanced - Fixed paths, error handling |
| `.env.example` | Created - Env reference |

**You're ready to deploy! 🚀**
