 # 👨‍💼 Employee Attrition Prediction System

A Machine Learning web application that predicts whether an employee is likely to leave the company based on personal, job, salary, and experience-related information.

The application is built using **Python, Scikit-learn, and Streamlit**.

---

## 📌 Project Overview

Employee attrition is one of the biggest challenges for organizations. This project uses historical employee data to predict the likelihood of an employee leaving the company, helping HR teams make data-driven decisions.

---

## 🚀 Features

- Employee Attrition Prediction
- User-friendly Streamlit Interface
- Professional Feature Engineering
- Logistic Regression Model
- Data Scaling
- One-Hot Encoding
- Probability-based Risk Prediction
- Low / Medium / High Attrition Risk Classification

---

## 📂 Dataset

IBM HR Analytics Employee Attrition Dataset

Target Variable:

- Attrition
  - Yes → Employee Left
  - No → Employee Stayed

---

## 📊 Exploratory Data Analysis (EDA)

Performed detailed EDA including:

- Missing Value Analysis
- Duplicate Value Check
- Class Distribution
- Univariate Analysis
- Bivariate Analysis
- Correlation Analysis
- Count Plots
- Box Plots
- Histograms
- Heatmap

### Key Observations

- Employees working overtime were more likely to leave.
- Employees with lower monthly income showed higher attrition.
- Job Satisfaction and Job Involvement influenced attrition.
- Distance from home had a moderate impact.
- Employees with frequent job changes tended to leave more often.

---

## ⚙️ Feature Engineering

Created new features:

- income_per_year
- income_group

Applied:

- One-Hot Encoding
- Feature Scaling using StandardScaler

---

## 🤖 Machine Learning Models

Models Tested:

- Logistic Regression
- Decision Tree
- Naive Bayes
- K-Nearest Neighbors
- Support Vector Machine
- Random Forest
- Gradient Boosting
- XGBoost
- AdaBoost

Final Selected Model:

✅ Logistic Regression

Reason:

- Better Recall
- Balanced F1 Score
- Suitable for Imbalanced Dataset after applying class_weight

---

## 📈 Model Performance

| Metric | Score |
|---------|-------|
| Accuracy | 71.6% |
| Precision | 28.8% |
| Recall | 65.7% |
| F1 Score | 40.0% |

Hyperparameter tuning was performed using RandomizedSearchCV.

---

## 🖥️ Streamlit Application

The application allows users to enter employee information such as:

- Age
- Gender
- Education
- Department
- Job Role
- Monthly Income
- Hourly Rate
- Performance Rating
- Total Working Years
- Number of Companies Worked
- Distance From Home
- Overtime Status

The app predicts:

- 🟢 Low Attrition Risk
- 🟡 Medium Attrition Risk
- 🔴 High Attrition Risk

along with the predicted probability.

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Joblib
- Streamlit

---

## 📁 Project Structure

```
Employee-Attrition-Prediction/
│
├── app.py
├── LogisticRegression.pkl
├── scaler.pkl
├── columns.pkl
├── requirements.txt
├── employee_attrition.ipynb
├── README.md
└── dataset.csv
```

---

## ▶️ Installation

Clone the repository

```bash
git clone https://github.com/your-username/Employee-Attrition-Prediction.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 📷 Screenshots

(![Employee attrition prediction system Streamlit interface showing personal and job information fields with age slider gender radio buttons education and job role dropdowns and a dark themed layout](image.png))

---

## 📌 Future Improvements

- SMOTE for class imbalance
- Cross Validation Pipeline
- Model Explainability using SHAP
- Docker Deployment
- Cloud Deployment using AWS/Azure
- Model Monitoring

---

## 👨‍💻 Author

**Abhay Solanki**

Data Science Student

GitHub: https://github.com/ABHAYBHAI013

---

⭐ If you found this project useful, consider giving it a star.
