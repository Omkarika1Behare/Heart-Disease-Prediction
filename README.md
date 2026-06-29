# ❤️ Heart Disease Prediction

A Machine Learning web application that predicts whether a patient is likely to have heart disease based on medical parameters. The project uses multiple machine learning algorithms and deploys the best-performing model using Streamlit.

---

## 📌 Project Overview

This project analyzes a heart disease dataset, performs data cleaning and exploratory data analysis (EDA), trains multiple machine learning models, compares their performance, and deploys the best model as an interactive Streamlit application.

---

## 🚀 Features

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Duplicate Removal
- Correlation Analysis
- Multiple Machine Learning Models
- Model Comparison
- Prediction Confidence
- Interactive Streamlit Web Application

---

## 📂 Dataset

- Dataset: UCI Heart Disease Dataset
- Records: 302
- Features: 13
- Target Variable:
  - 0 = No Heart Disease
  - 1 = Heart Disease

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit

---

## 🤖 Machine Learning Models

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

---

## 📊 Model Accuracy

| Model | Accuracy |
|--------|----------|
| Logistic Regression | 81.97% |
| Decision Tree | 77.05% |
| Random Forest | 86.89% |

Random Forest achieved the highest accuracy and was selected for deployment.

---

## 📁 Project Structure

Heart_Disease_Prediction/

├── app.py

├── model.py

├── main.py

├── heart.csv

├── heart_cleaned.csv

├── forest_model.pkl

├── requirements.txt

├── README.md

├── .gitignore

└── Screenshots/

---

## 📸 Screenshots

### Data Cleaning

(Add Screenshot)

### Exploratory Data Analysis

(Add Screenshot)

### Streamlit Application

(Add Screenshot)

---

## ▶️ Run the Project

Clone the repository

```bash
git clone <repository-url>
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run Streamlit

```bash
streamlit run app.py
```

---

## 📈 Future Improvements

- Hyperparameter Tuning
- Additional Classification Models
- Improved UI Design
- Model Explainability
- Cloud Deployment

---

## 👨‍💻 Developer

Omkarika Lalit Behare

Electronics and Telecommunication Engineering

Sinhgad Institute of Technology and Science, Narhe

---

## ⚠ Disclaimer

This application is intended for educational purposes only and should not be used as a substitute for professional medical diagnosis.