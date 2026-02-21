# Medical Insurance Cost Prediction

A Machine Learning web application that predicts medical insurance charges based on user inputs.

Built using:
- XGBoost Regressor
- Linear Regression
- Decision Tree
- Flask (for deployment)

---

## Project Overview

This project predicts insurance costs using the following features:

- Age
- BMI
- Smoker Status
- Number of Children

The model was trained using XGBoost with hyperparameter tuning and compared against:

- Linear Regression
- Decision Tree Regressor

Evaluation Metrics Used:
- MAE (Mean Absolute Error)
- RMSE (Root Mean Squared Error)
- R² Score

---

## Model Performance

XGBoost outperformed Linear Regression and Decision Tree in terms of generalization and predictive accuracy.

---

## Web Application

The Flask application provides:

- Clean UI with animated linear gradient background
- Interactive input form
- Real-time insurance cost prediction

---

## Project Structure

Medical-Insurance-Cost-Prediction/
│
├── app.py
├── xgboost_insurance_model.pkl
├── requirements.txt
├── README.md
│
├── templates/
│     └── index.html
│
└── static/
└── style.css

---

## Future Improvements

- Add SHAP explainability
- Deploy to Render / Railway
- Add Docker support
- Improve UI with advanced animations

---

## Author
A.Raghu Ram
Built as a Machine Learning portfolio project.