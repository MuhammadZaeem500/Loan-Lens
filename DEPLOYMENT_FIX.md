# Deployment Fix Guide

Solutions for common deployment issues with Loan Lens on Render.

## Critical Issue: Gradio vs FastAPI Conflict

### Problem

If you see errors like "IndexError: list index out of range" in Gradio's blocks.py, this means:
- Gradio is installed in requirements.txt
- Gradio is trying to run instead of FastAPI
- Both frameworks are conflicting

### Solution

Remove Gradio completely:

**In requirements.txt, delete this line:**
```
gradio
```

**Delete these files from your repository:**
```
app.py (if it uses Gradio)
```

**Keep these files:**
```
main.py (FastAPI application)
index.html (HTML frontend)
```

**Push to GitHub:**
```bash
git add requirements.txt
git rm app.py
git commit -m "Remove Gradio, use FastAPI only"
git push origin main
```

Render will auto-redeploy. The error should be gone.

## Issue: Models Not Found

### Problem

Error: "FileNotFoundError: models/logistic_regression_model.pkl"

### Cause

Model files aren't in the GitHub repository.

### Solution

1. Add models to git:
```bash
git add models/
git commit -m "Add trained ML models"
git push origin main
```

2. Verify they're on GitHub:
   - Go to github.com/YourUsername/Loan-Lens
   - Navigate to models/ folder
   - You should see both .pkl files

3. Redeploy on Render

## Issue: Import Errors

### Problem

Error messages about imports failing (e.g., "ModuleNotFoundError")

### Solution

Check requirements.txt has all dependencies:

```bash
# Locally, test importing
python3 -c "from main import app; print('OK')"
```

If it fails, add missing packages to requirements.txt:

```bash
# See what's needed
pip list | grep -i fastapi
pip list | grep -i joblib
```

Then add to requirements.txt:
```
fastapi==0.104.1
uvicorn[standard]==0.24.0
joblib==1.3.2
scikit-learn==1.3.2
pandas==2.1.1
numpy==1.26.2
pydantic==2.5.0
gunicorn==21.2.0
```

## Issue: Dependency Conflicts

### Problem

Build fails during "pip install -r requirements.txt"

### Solution

Use pinned versions (specific version numbers):

Bad:
```
fastapi
scikit-learn
```

Good:
```
fastapi==0.104.1
scikit-learn==1.3.2
```

To find compatible versions:
```bash
# Locally, check what you have installed
pip freeze | grep fastapi
pip freeze | grep scikit-learn
```

Copy those exact versions to requirements.txt.

## Issue: Application Crashes on Startup

### Problem

Deployment succeeds but app crashes immediately with 500 error

### Solution

1. Test locally first:
```bash
python main.py
```

2. If it works locally but fails on Render, check:
   - PORT environment variable handling
   - File paths (use relative paths, not absolute)
   - Missing environment variables

3. Example fix for PORT:
```python
import os
port = int(os.getenv("PORT", 8000))
```

4. Push and redeploy

## Issue: Slow Response / Timeouts

### Problem

Request takes too long or times out

### Cause

- Free tier has limited resources
- Model loading takes too long
- Many requests at once

### Solution

For immediate fix:
- Upgrade to paid tier ($7/month)
- Or wait a bit (free tier is slow)

For code optimization:
- Load model once at startup (not per request)
- Use async/await for I/O
- Cache responses

## Issue: Static Files Not Found

### Problem

HTML not loading, CSS/JS 404 errors

### Cause

Frontend files not served correctly

### Solution

Verify in main.py:
```python
@app.get("/", response_class=HTMLResponse)
async def root():
    index_path = BASE_DIR / "index.html"
    if index_path.exists():
        with open(index_path, "r", encoding="utf-8") as f:
            return f.read()
    return "<h1>Frontend not found</h1>"
```

Verify index.html is in root:
```bash
ls -la index.html
# Should show: -rwx------  1 user  staff  19632 Nov 28 index.html
```

## Issue: CORS Errors

### Problem

API requests from frontend fail with CORS error

### Solution

Verify in main.py:
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

This allows requests from anywhere.

## Issue: Health Check Failing

### Problem

GET /health returns error or 500

### Solution

Health endpoint should be simple:
```python
@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "model_loaded": model is not None,
        "message": "API is running"
    }
```

Test locally:
```bash
curl http://localhost:8000/health
```

## Debugging Steps

When something fails:

1. Check the logs:
   - Render dashboard > your service > Logs tab
   - Look for red error messages

2. Test locally:
   - Run `python main.py`
   - Try same curl request
   - Check if error happens

3. Check files:
   - Are all .py files syntactically correct?
   - Are all imports available?
   - Are all files committed to GitHub?

4. Verify requirements:
   - Run `pip install -r requirements.txt` locally
   - Does it complete without errors?

5. Check configuration:
   - Procfile syntax correct?
   - render.yaml valid YAML?
   - All paths relative, not absolute?

## Common Checklist

Before redeploying:

- [ ] No Gradio in requirements.txt
- [ ] No app.py (or it uses FastAPI, not Gradio)
- [ ] main.py runs locally without errors
- [ ] models/ directory committed to GitHub
- [ ] index.html in root directory
- [ ] requirements.txt has pinned versions
- [ ] No uncommitted changes in git
- [ ] All changes pushed to main branch

## Still Having Issues?

If nothing here fixes it:

1. Delete the service on Render and redeploy from scratch
2. Check the official guides:
   - RENDER_DEPLOYMENT.md (detailed guide)
   - DEPLOY_TO_RENDER.md (quick start)
3. Look at Render logs for specific error messages
4. Test everything locally first

Remember: If it works locally, it should work on Render (with same Python version and dependencies).
