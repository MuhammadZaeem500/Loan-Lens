# Loan Lens Render Deployment Guide

Complete guide to deploying Loan Lens to Render with detailed explanations.

## Understanding the Deployment Architecture

### What is Render?

Render is a cloud platform that hosts web applications. It handles:
- Server infrastructure
- SSL certificates (HTTPS)
- Automatic scaling
- Monitoring and logs
- Free tier with limited resources

### Application Stack

The deployment uses:
- FastAPI - Python web framework for the API
- Uvicorn - ASGI server that runs FastAPI
- Gunicorn - Production-grade server wrapper around Uvicorn
- Docker - Containerization (Render handles this)

### How It Works

1. You push code to GitHub
2. Render detects the push
3. Render builds a Docker image
4. Dependencies are installed
5. Application starts with the specified command
6. App is accessible via HTTPS URL

## Pre-Deployment Checklist

Before deploying, verify:

- Code is on GitHub (main branch)
- No uncommitted changes
- requirements.txt has no Gradio
- main.py imports work locally
- models/ directory with both .pkl files exists
- index.html is in root directory
- Procfile exists with correct command
- render.yaml exists (optional but recommended)

## Detailed Setup Steps

### Step 1: Prepare Your Repository

Ensure everything is committed to GitHub:

```bash
cd /path/to/Loan-Lens
git status
git log --oneline -5
```

Your repository should have:
```
Loan-Lens/
├── main.py
├── index.html
├── requirements.txt
├── Procfile
├── render.yaml
├── models/
│   ├── logistic_regression_model.pkl
│   └── scaler.pkl
└── [other files]
```

### Step 2: Create Render Account

1. Visit https://render.com
2. Click "Sign Up"
3. Use GitHub to sign up (easiest)
4. Grant Render access to your GitHub account

### Step 3: Connect GitHub Repository

1. In Render dashboard, click "New +"
2. Select "Web Service"
3. Click "Connect account" if not done
4. Find your Loan-Lens repository in the list
5. Click "Connect"

### Step 4: Configure the Service

Fill in the deployment form:

**Basic Settings:**
- Name: `loan-lens` (choose your name)
- Environment: `Python 3`
- Region: Select closest to you (us-east-1 for US)
- Branch: `main`
- Root Directory: (leave empty)

**Build & Start:**
- Build Command: `pip install -r requirements.txt`
- Start Command: (Render reads from Procfile or render.yaml)

If you have render.yaml, Render auto-detects the configuration. Otherwise:

**Without render.yaml:**
- Start Command: `gunicorn -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:$PORT main:app`

**Instance Type:**
- Select "Free" for testing
- Use "Standard" for production

### Step 5: Deploy

1. Review all settings
2. Click "Create Web Service"
3. Wait for deployment to complete (3-5 minutes)

Render will show:
- Build logs as it installs dependencies
- Starting logs as it launches the app
- Status changes from "Building" to "Live"

### Step 6: Access Your App

Once deployed, you'll get a URL like:
```
https://loan-lens-abc123.onrender.com
```

Test it:

**Frontend:**
```
https://loan-lens-abc123.onrender.com
```

**Health Check:**
```
https://loan-lens-abc123.onrender.com/health
```

**API Documentation:**
```
https://loan-lens-abc123.onrender.com/docs
```

## Configuration Files Explained

### Procfile

Tells Render how to start the application:
```
web: gunicorn -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:$PORT main:app
```

Breakdown:
- web: - Type of process
- gunicorn - Production server
- -w 4 - Use 4 worker processes
- -k uvicorn.workers.UvicornWorker - Use Uvicorn workers
- -b 0.0.0.0:$PORT - Bind to all interfaces on specified port
- main:app - Import app from main.py

### requirements.txt

Lists all Python dependencies (must NOT include Gradio):
```
fastapi==0.104.1
uvicorn[standard]==0.24.0
gunicorn==21.2.0
joblib==1.3.2
scikit-learn==1.3.2
pandas==2.1.1
numpy==1.26.2
pydantic==2.5.0
```

## Common Issues and Solutions

### Internal Server Error (500)

This usually means the application crashed on startup.

Check the logs:
1. Go to Render dashboard
2. Click your service
3. Go to Logs tab
4. Look for error messages

Common causes:
- Requirements.txt has wrong package versions
- main.py has import errors
- Models directory not found
- Database connection failed

Solution:
1. Test locally: `python main.py`
2. Fix any errors
3. Commit and push to GitHub
4. Render auto-redeploys

### Model Not Found

If you see "FileNotFoundError: models/logistic_regression_model.pkl"

Verify:
- models/ directory exists in repository
- Both .pkl files are present
- Files are committed to GitHub (not in .gitignore)

Solution:
1. Run locally to test
2. Add models/ to git if missing
3. Push and redeploy

### Timeout / Service Unavailable

Render free tier has limited resources. If service is slow:
- Wait a few seconds (service might be "waking up")
- Upgrade to paid tier for better performance
- Optimize code if too slow

### Dependencies Conflict

If build fails during pip install:
- Never use Gradio with FastAPI
- Use pinned versions (e.g., `fastapi==0.104.1` not `fastapi`)
- Test locally: `pip install -r requirements.txt`

### Application Won't Start

If you see startup errors in logs:
1. Check requirements.txt syntax
2. Verify all imports in main.py work
3. Ensure PORT environment variable is handled
4. Test with: `python -m uvicorn main:app`

## Environment Variables

For sensitive data or configuration:

Add in Render dashboard:
1. Service settings
2. Environment tab
3. Add variable (e.g., API_KEY=value)

Access in Python:
```python
import os
api_key = os.getenv("API_KEY")
```

## Monitoring Your App

Check logs regularly for:
- Errors or exceptions
- Slow requests
- Failed predictions
- Server crashes

## Redeploying

To update your deployed app:
```bash
git add .
git commit -m "Update: Description of changes"
git push origin main
```

Render automatically detects the push and redeploys.

## Support and Help

If something goes wrong:
1. Check Render logs first
2. Test locally to reproduce issue
3. Review DEPLOYMENT_FIX.md for common fixes
4. Visit render.com/docs for documentation

Your app should now be live and accessible to everyone!
