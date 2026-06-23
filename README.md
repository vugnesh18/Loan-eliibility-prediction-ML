# Loan Eligibility Prediction

## 📌 Project Overview

The Loan Eligibility Prediction project uses Machine Learning algorithms to predict whether a loan application should be approved or rejected based on applicant details such as income, education, employment status, credit history, and other factors.

This project helps financial institutions automate the loan approval process, reduce manual effort, and improve decision-making accuracy.

---

## 🚀 Features

- Data preprocessing and cleaning
- Handling missing values
- Exploratory Data Analysis (EDA)
- Feature engineering
- Machine Learning model training
- Loan approval prediction
- Model evaluation and performance metrics
- User-friendly prediction interface

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook


---

## 📊 Dataset Features

| Feature | Description |
|----------|-------------|
| Gender | Applicant gender |
| Married | Marital status |
| Dependents | Number of dependents |
| Education | Education level |
| Self_Employed | Self-employed status |
| ApplicantIncome | Applicant income |
| CoapplicantIncome | Co-applicant income |
| LoanAmount | Requested loan amount |
| Loan_Amount_Term | Loan repayment term |
| Credit_History | Credit history status |
| Property_Area | Urban, Semiurban, or Rural |
| Loan_Status | Loan approval status (Target Variable) |

---

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

5. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

Run the application:

```bash
python app.py
```

Or open the Jupyter notebook:

```bash
jupyter notebook
```

---

## 🤖 Machine Learning Workflow

1. Data Collection
2. Data Cleaning
3. Exploratory Data Analysis
4. Feature Engineering
5. Data Splitting
6. Model Training
7. Model Evaluation
8. Prediction

---

## 📈 Evaluation Metrics

- Accuracy Score
- Precision
- Recall
- F1 Score
- Confusion Matrix

---

## 🔮 Sample Prediction

Input:

```python
{
    "Gender": "Male",
    "Married": "Yes",
    "ApplicantIncome": 5000,
    "CoapplicantIncome": 2000,
    "LoanAmount": 150,
    "Credit_History": 1
}
```

Output:

```text
Loan Approved
```

---

## 🌟 Future Improvements

- Deploy using Flask or Streamlit
- Hyperparameter tuning
- Feature selection optimization
- Support for real-time predictions
- Integration with cloud platforms

---

