🌟 Introduction

Customer churn prediction is one of the most powerful real-world ML use cases used across telecom, SaaS, banking, and subscription-based companies.
In this project, I built a production-ready churn prediction system, starting from data preprocessing to deploying a fully functional prediction API using FastAPI.

This article walks through the entire workflow:
✓ Data Cleaning
✓ Feature Engineering
✓ Model Building
✓ Pipeline Creation
✓ Deployment with FastAPI
✓ Real-time prediction

📊 Dataset

I used the Telco Customer Churn Dataset (IBM).
It contains demographic info, service usage, billing patterns, and whether a customer churned or not.

🧹 Step 1: Data Cleaning & Preprocessing

Key operations done:

Removed customerID

Converted TotalCharges to numeric

Handled missing values

Encoded categorical features

Scaled numeric features

Built a unified ColumnTransformer pipeline

🤖 Step 2: Model Training

I experimented with:

Logistic Regression

Random Forest

XGBoost

Random Forest gave the best performance with stable F1-score and ROC-AUC.
The complete ML pipeline was wrapped inside a scikit-learn Pipeline, making deployment seamless.

💾 Step 3: Saving the Model

The final pipeline was saved using:

joblib.dump(model, "models/best_model.pkl")


This ensures the model + preprocessing steps stay together.

🚀 Step 4: Deploying with FastAPI

I built an API where users can POST customer details and get real-time churn predictions.

FastAPI makes deployment clean, fast, and production-friendly.

Example response:

{
  "churn": 0,
  "probability": 0.3466
}


This means:
The customer is unlikely to churn (34% risk).

🧪 Step 5: Testing the API

Using Postman or FastAPI docs, you can send a JSON payload with all required customer fields.
The model returns both prediction and churn probability.

🎯 Final Thoughts

This project taught me:

How to structure ML projects properly

How to build clean preprocessing pipelines

How to deploy models in real-world scenarios

How to create production-ready APIs

End-to-end ML is not just training a model — it’s about building something usable.