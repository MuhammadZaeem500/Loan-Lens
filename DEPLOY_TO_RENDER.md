# Deploy Loan Lens to Render - Quick Start (5 Minutes)

## Prerequisites

- GitHub account with the Loan Lens repository
- Render account (free at render.com)
- Git command line or GitHub Desktop

## Quick Deploy Steps

### 1. Prepare Your Code (1 minute)

Make sure you have the latest code committed:

```bash
cd /path/to/Loan-Lens
git status
git add .
git commit -m "Ready for Render deployment"
git push origin main
```

### 2. Go to Render (1 minute)

Visit https://render.com and sign in with your GitHub account.

### 3. Create New Web Service (1 minute)

1. Click "New +" button
2. Select "Web Service"
3. Connect your GitHub repository
4. Find and select the "Loan-Lens" repository
5. Click "Connect"

### 4. Configure Service (1 minute)

The form will appear with these fields:

- Name: `loan-lens` (or your preferred name)
- Environment: `Python 3`
- Region: Choose closest to you
- Branch: `main`
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:$PORT main:app`

If you have render.yaml in your repo, Render will auto-detect the configuration.

### 5. Deploy (1 minute)

Click "Create Web Service" and wait for deployment to complete.

Render will:
- Build the Docker image
- Install dependencies
- Start the FastAPI server
- Assign you a URL

## After Deployment

Your app will be live at: `https://your-service-name.onrender.com`

Test it:
- Frontend: Visit the URL in your browser
- Health check: `https://your-service-name.onrender.com/health`
- API docs: `https://your-service-name.onrender.com/docs`

## Troubleshooting

If you see Internal Server Error:
1. Check the Render logs (Logs tab in Render dashboard)
2. Make sure requirements.txt doesn't have Gradio
3. Verify main.py exists and is correct
4. Check that models/ directory is included

See DEPLOYMENT_FIX.md for common issues and solutions.

## Important Files for Deployment

- `main.py` - FastAPI application
- `requirements.txt` - Python dependencies
- `Procfile` - Start command (optional, Render reads this)
- `render.yaml` - Render configuration (optional, recommended)
- `index.html` - Frontend
- `models/` - ML model files

All these files must be in your GitHub repository.

## Support

If deployment fails, check:
- Build logs in Render dashboard
- requirements.txt syntax
- main.py imports work correctly
- All model files are present

Good luck! Your app should be live in minutes.
