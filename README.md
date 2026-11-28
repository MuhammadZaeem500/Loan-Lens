## Loan Lens Application

The trained Machine Learning model is integrated into a web application using FastAPI as the backend and HTML, CSS, and JavaScript for the frontend.

The application accepts:

- Applicant information
- Education
- Employment information
- Annual income
- Requested loan amount
- Loan term
- CIBIL score
- Asset information

It returns:

- Predicted loan status
- Approval probability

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

## Loan Lens Application

The trained model was integrated into an interactive application using
Gradio.

The application accepts:

- Applicant information
- Education
- Employment information
- Annual income
- Requested loan amount
- Loan term
- CIBIL score
- Asset information

It returns:

- Predicted loan status
- Approval probability

### Application Interface

![Loan Lens Application](images/application-ui.png)

### Approved Prediction Example

![Approved Prediction](images/approved-prediction.png)

### Rejected Prediction Example

![Rejected Prediction](images/rejected-prediction.png)

## Project Structure

  Loan-Lens/
├── api/
│   └── index.py
├── data/
│   └── LoanLens.csv
├── images/
│   ├── application-ui.png
│   ├── approved-prediction.png
│   ├── rejected-prediction.png
│   ├── prediction-test-case.png
│   ├── annual-income-vs-loan-approval.png
│   ├── cibil-score-vs-loan-approval.png
│   └── loan-approval-distribution.png
├── models/
│   ├── logistic_regression_model.pkl
│   └── scaler.pkl
├── notebooks/
│   └── LoanLens.ipynb
├── config.py
├── index.html
├── main.py
├── Procfile
├── render.yaml
├── requirements.txt
├── .gitignore
├── .python-version
└── README.md

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Logistic Regression
- StandardScaler
- FastAPI
- Uvicorn
- HTML
- CSS
- JavaScript
- Google Colab
- Git
- GitHub
- Render

## Running the Project Locally

Clone the repository:

```bash
git clone https://github.com/MuhammadZaeem500/Loan-Lens.git
```

Move into the project directory:

```bash
cd Loan-Lens
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the environment on macOS/Linux:

```bash
source .venv/bin/activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Start the FastAPI application:

```bash
uvicorn api.index:app --reload
```

Open the application in your browser:

```text
http://127.0.0.1:8000
```

### API Documentation

FastAPI automatically provides interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### Health Check

```text
http://127.0.0.1:8000/health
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

## Live Demo

https://loan-lens-vkb3.onrender.com/

## Disclaimer

Loan Lens was developed for educational and portfolio purposes.

The predictions produced by this application should not be used to make
real financial or lending decisions.