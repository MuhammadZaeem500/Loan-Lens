## 🚀 Loan Lens Application

The trained Machine Learning model is integrated into a full-stack web application using **FastAPI** as the backend and **HTML, CSS, and JavaScript** for the frontend. The application is deployed on **Render** for production use.

### ✨ Latest Updates (November 2026)

- ✅ **FastAPI-only deployment** - Removed Gradio framework
- ✅ **Fixed deployment issues** - Resolved internal server errors
- ✅ **Production-ready** - Using Gunicorn + Uvicorn for Render
- ✅ **Professional UI** - Blue & white responsive design
- ✅ **Pinned dependencies** - Stable and compatible versions
- ✅ **Full documentation** - Comprehensive deployment guides

### Application Features

**Input:**
- Number of dependents
- Education level (Graduate/Non-Graduate)
- Employment status (Self-employed/Not self-employed)
- Annual income
- Requested loan amount
- Loan term
- CIBIL score
- Asset values (residential, commercial, luxury, bank)

**Output:**
- Loan approval status (Approved/Rejected)
- Approval probability (percentage)
- Rejection probability (percentage)

## Project Overview

The goal of Loan Lens is to demonstrate the complete Machine Learning
workflow, from understanding a real-world problem to deploying a working
prediction application.

The project covers:

- Problem definition
- Dataset collection and exploration
- Data cleaning and preprocessing
- Exploratory Data Analysis (EDA)
- Model training
- Model evaluation
- Prediction on unseen data
- Interactive application development
- Deployment

## Problem Statement

Loan approval is a binary classification problem.

The goal is to use applicant, financial, credit, and asset information
to predict one of two classes:

- Approved
- Rejected

The target variable is:

`loan_status`

## Dataset

The project uses a publicly available Loan Approval Prediction dataset.

The original dataset contains 4,269 records and 13 columns.

Important features include:

- Number of dependents
- Education
- Self-employment status
- Annual income
- Loan amount
- Loan term
- CIBIL score
- Residential assets value
- Commercial assets value
- Luxury assets value
- Bank asset value

The `loan_id` column was not used for model training because it is only
an identifier.

## Data Cleaning and Preprocessing

Before model training, the dataset was prepared by:

- Checking missing values
- Checking duplicate records
- Checking data types
- Cleaning categorical values
- Encoding categorical variables
- Removing the identifier column
- Separating features and target
- Splitting the dataset into training and testing sets
- Scaling numerical features using StandardScaler

The scaler was fitted using the training data and then applied to the
testing data.

## Exploratory Data Analysis

Exploratory Data Analysis was performed to understand patterns and
relationships in the dataset.

### Loan Approval Distribution

![Loan Approval Distribution](images/loan-approval-distribution.png)

The dataset contains both approved and rejected applications, with more
approved applications than rejected applications.

### CIBIL Score and Loan Approval

![CIBIL Score vs Loan Approval](images/cibil-score-vs-loan-approval.png)

CIBIL score showed the strongest relationship with loan approval.
Its correlation with loan status was approximately 0.77.

Approved applicants generally had higher CIBIL scores than rejected
applicants.

### Annual Income and Loan Approval

![Annual Income vs Loan Approval](images/annual-income-vs-loan-approval.png)

Annual income showed very little direct linear relationship with loan
approval in this dataset.

## Machine Learning Model

Logistic Regression was selected because Loan Approval Prediction is a
binary classification problem.

The dataset was divided into:

- 80% training data
- 20% testing data

The training features were standardized using StandardScaler before
training the Logistic Regression model.

## Model Evaluation

The trained model was evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix
- ROC-AUC

### Evaluation Results

| Metric | Score |
| --- | ---: |
| Accuracy | 92.62% |
| Precision | 0.89 |
| Recall | 0.92 |
| F1 Score | 0.90 |
| ROC-AUC | 0.93 |

## Application Architecture

The application consists of:

### Backend (FastAPI)
- **Framework:** FastAPI with Uvicorn ASGI server
- **ML Model:** Logistic Regression with StandardScaler preprocessing
- **API Endpoints:**
  - `GET /` - Serves the HTML frontend
  - `POST /api` - Accepts loan applications and returns predictions
  - `GET /health` - Health check endpoint
  - `GET /docs` - Interactive API documentation (Swagger UI)
  - `GET /{path}` - Catch-all for SPA routing

### Frontend
- **Framework:** HTML5 + CSS3 + Vanilla JavaScript
- **Design:** Professional blue & white responsive layout
- **Features:**
  - Form validation for all inputs
  - Real-time form handling
  - Loading states during predictions
  - Clear display of approval status and probabilities
  - Responsive design for mobile and desktop

### Deployment
- **Platform:** Render (Free tier)
- **Server:** Gunicorn with Uvicorn workers
- **Configuration:** render.yaml and Procfile

### Application Interface

The application provides an intuitive form-based interface:

**Main Application Form:**

![Loan Lens Application UI](images/application-ui.png)

The form includes:
- 11 input fields for applicant information
- Professional blue and white design
- Real-time form validation
- Clear submission button
- Responsive layout for all devices

### Prediction Results

**Approved Loan Application:**

![Approved Prediction Result](images/approved-prediction.png)

When an application is approved:
- Status displays "Approved" with a checkmark
- Shows approval probability (usually 50%+)
- Displays rejection probability
- Clear visual feedback to the user

**Rejected Loan Application:**

![Rejected Prediction Result](images/rejected-prediction.png)

When an application is rejected:
- Status displays "Rejected" 
- Shows approval probability (usually below 50%)
- Displays rejection probability
- Clear visual feedback to the user

### Key Design Features

- Professional blue and white color scheme
- Large, readable fonts
- Clear status indicators
- Percentage-based probability display
- Mobile-responsive layout
- Loading states during prediction
- Error messages for invalid inputs

## Project Structure

```
Loan-Lens/
├── api/
│   └── index.py                              # API utilities (optional)
├── data/
│   └── LoanLens.csv                          # Original dataset (4,269 records)
├── images/
│   ├── loan-approval-distribution.png
│   ├── cibil-score-vs-loan-approval.png
│   ├── annual-income-vs-loan-approval.png
│   └── ...
├── models/
│   ├── logistic_regression_model.pkl         # Trained ML model
│   └── scaler.pkl                            # StandardScaler for feature normalization
├── notebooks/
│   └── LoanLens.ipynb                        # Jupyter notebook with full ML pipeline
│
├── main.py                                   # FastAPI application (PRIMARY)
├── index.html                                # HTML frontend
├── config.py                                 # Configuration
├── requirements.txt                          # Dependencies (FastAPI, Uvicorn, scikit-learn, etc.)
├── Procfile                                  # Render production configuration
├── render.yaml                               # Render service definition
├── .gitignore                                # Git ignore rules
├── .python-version                           # Python version specification
├── DEPLOYMENT_FIX.md                         # Deployment troubleshooting guide
├── DEPLOY_TO_RENDER.md                       # Deployment instructions
├── RENDER_DEPLOYMENT.md                      # Detailed deployment guide
├── FRONTEND_TEST_CASES.md                    # Frontend test scenarios
└── README.md                                 # This file
```

**Key Files:**
- **main.py** - FastAPI server that handles both frontend and API requests
- **index.html** - Professional responsive HTML interface
- **requirements.txt** - Python dependencies (no Gradio, FastAPI-only)
- **models/** - Pre-trained ML model and scaler pickle files

## Technologies Used

### Data Science & Machine Learning
- **Python 3.12+**
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **Matplotlib** - Data visualization
- **Seaborn** - Statistical data visualization
- **Scikit-learn** - Machine learning
  - Logistic Regression classifier
  - StandardScaler for feature normalization
  - Train-test split, model evaluation metrics

### Backend
- **FastAPI** - Modern Python web framework
- **Uvicorn** - ASGI server
- **Gunicorn** - Production-grade WSGI HTTP Server
- **Pydantic** - Data validation using Python type annotations
- **Joblib** - Model and scaler persistence

### Frontend
- **HTML5** - Markup
- **CSS3** - Styling with responsive design
- **Vanilla JavaScript** - Client-side logic
- **TailwindCSS** - Utility-first CSS framework
- **Google Fonts** - Typography

### DevOps & Deployment
- **Git** - Version control
- **GitHub** - Repository hosting
- **Render** - Cloud platform (Free tier)
- **Docker** - Containerization (via Render)
- **pip** - Python package manager

### Development Tools
- **Google Colab** - ML development and experimentation
- **Jupyter Notebook** - Interactive data exploration
- **Python virtual environments** - Dependency isolation

## Running the Project Locally

### Prerequisites
- Python 3.12 or higher
- Git
- pip (usually comes with Python)

### Setup Instructions

**1. Clone the repository:**
```bash
git clone https://github.com/MuhammadZaeem500/Loan-Lens.git
cd Loan-Lens
```

**2. Create a virtual environment:**
```bash
python3 -m venv .venv
```

**3. Activate the virtual environment:**

On macOS/Linux:
```bash
source .venv/bin/activate
```

On Windows:
```bash
.venv\Scripts\activate
```

**4. Install dependencies:**
```bash
pip install -r requirements.txt
```

**5. Start the FastAPI application:**
```bash
python main.py
```

Or with auto-reload for development:
```bash
uvicorn main:app --reload
```

**6. Open in your browser:**
```
http://127.0.0.1:8000
```

### API Documentation

FastAPI provides interactive Swagger UI documentation:
```
http://127.0.0.1:8000/docs
```

Also available as ReDoc:
```
http://127.0.0.1:8000/redoc
```

### Health Check Endpoint

Check if the API is running:
```bash
curl http://127.0.0.1:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "model_loaded": true,
  "message": "Loan Lens API is running"
}
```

### Testing the Prediction API

**Example request:**
```bash
curl -X POST http://127.0.0.1:8000/api \
  -H "Content-Type: application/json" \
  -d '{
    "no_of_dependents": 1,
    "education": "Graduate",
    "self_employed": "No",
    "income_annum": 5000000,
    "cibil_score": 800,
    "loan_amount": 2000000,
    "loan_term": 10,
    "residential_assets_value": 1000000,
    "commercial_assets_value": 500000,
    "luxury_assets_value": 400000,
    "bank_asset_value": 2000000
  }'
```

**Example response:**
```json
{
  "status": "success",
  "prediction": "Approved",
  "probabilities": "Approval Probability: 85.42%\nRejection Probability: 14.58%"
}
```

## Limitations

- The model was trained using a single publicly available dataset.
- Model predictions depend on the quality and characteristics of the
  training data.
- Logistic Regression is the only classification algorithm used in the
  current version.
- The model may not represent the lending rules used by real financial
  institutions.
- Fairness and bias across different groups have not yet been fully
  evaluated.
- The application is an educational Machine Learning project and should
  not be used for real lending decisions.

## Future Improvements

Future versions could include:

- Comparison with other classification algorithms
- Hyperparameter tuning
- Additional feature engineering
- Cross-validation
- Model explainability
- Fairness and bias analysis
- Improved UI
- API development
- Model monitoring

## Deploying to Render

The application is configured for one-click deployment on Render.

### Quick Deploy

1. **Push to GitHub:**
```bash
git add .
git commit -m "Deploy full-stack Loan Lens on Render"
git push origin main
```

2. **Deploy on Render:**
   - Go to [render.com](https://render.com)
   - Connect your GitHub repository
   - Select the `Loan-Lens` repository
   - Render will auto-detect `render.yaml` configuration
   - Click "Deploy"

### Configuration Files

**Procfile** - Specifies how to run the application:
```
web: gunicorn -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:$PORT main:app
```

**render.yaml** - Render service definition:
```yaml
services:
  - type: web
    name: loan-lens
    env: python
    plan: free
    buildCommand: pip install -r requirements.txt
    startCommand: python main.py
```

For detailed deployment instructions, see [DEPLOY_TO_RENDER.md](DEPLOY_TO_RENDER.md)

## Live Demo

🚀 **https://loan-lens-vkb3.onrender.com/**

The application is live and ready to use!

### Testing the Live Application

1. **Frontend:** Open the URL in your browser
2. **Health Check:** `https://loan-lens-vkb3.onrender.com/health`
3. **API Docs:** `https://loan-lens-vkb3.onrender.com/docs`

## Disclaimer

Loan Lens was developed for **educational and portfolio purposes**.

**⚠️ Important:** The predictions produced by this application should **NOT** be used to make real financial or lending decisions. This is a demonstration of ML concepts and should not be relied upon for actual loan approval processes.

## Related Documentation

- [DEPLOY_TO_RENDER.md](DEPLOY_TO_RENDER.md) - Quick 5-minute deployment guide
- [RENDER_DEPLOYMENT.md](RENDER_DEPLOYMENT.md) - Detailed deployment guide
- [DEPLOYMENT_FIX.md](DEPLOYMENT_FIX.md) - Troubleshooting and fixes
- [FRONTEND_TEST_CASES.md](FRONTEND_TEST_CASES.md) - Test scenarios