💳 Credit Card Fraud Detection using Machine Learning

📌 Project Overview

This project uses Machine Learning to detect fraudulent credit card transactions. Since fraudulent transactions are extremely rare compared to legitimate ones, the dataset is highly imbalanced. The model is trained to accurately classify transactions as either Fraud or Normal.

🚀 Features

Data preprocessing and exploration
Handling imbalanced dataset
Feature scaling using StandardScaler
Model training with multiple algorithms
Hyperparameter tuning
Performance evaluation using multiple metrics
Streamlit web application for real-time prediction
🛠️ Technologies Used

Python
Pandas
NumPy
Matplotlib
Seaborn
Scikit-learn
XGBoost
Joblib
Streamlit
📂 Dataset

The project uses the Credit Card Fraud Detection Dataset containing anonymized transaction features (V1–V28), along with:

Time

Amount

Class

0 → Normal Transaction

1 → Fraudulent Transaction

🤖 Machine Learning Workflow

Data Loading
Data Cleaning
Exploratory Data Analysis (EDA)
Feature Scaling
Train-Test Split
Model Training
Hyperparameter Tuning
Model Evaluation
Model Saving using Joblib
Streamlit Deployment
📊 Evaluation Metrics

The model is evaluated using:

Accuracy
Precision
Recall
F1-Score
ROC-AUC Score
Confusion Matrix
Cross Validation Score
📁 Project Structure

Credit_Card_Fraud_Detection/ │── app.py │── credit_card.pkl │── credit_scaler.pkl │── requirements.txt │── README.md

📦 Requirements

streamlit numpy pandas matplotlib seaborn scikit-learn xgboost joblib

🌐 Deployment

The application can be deployed easily on Streamlit Community Cloud by connecting the GitHub repository.

👨‍💻 Author

Himanshu Patel

If you found this project useful, consider giving it a ⭐ on GitHub.
