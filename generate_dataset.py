import pandas as pd
import numpy as np

np.random.seed(42)

n_samples = 1000

data = {
    'Applicant_ID': range(1, n_samples + 1),
    'Gender': np.random.choice(['Male', 'Female'], n_samples),
    'Married': np.random.choice(['Yes', 'No'], n_samples),
    'Dependents': np.random.choice(['0', '1', '2', '3+'], n_samples),
    'Education': np.random.choice(['Graduate', 'Not Graduate'], n_samples),
    'Self_Employed': np.random.choice(['Yes', 'No'], n_samples),
    'ApplicantIncome': np.random.randint(1500, 20000, n_samples),
    'CoapplicantIncome': np.random.randint(0, 10000, n_samples),
    'LoanAmount': np.random.randint(50, 700, n_samples),
    'Loan_Amount_Term': np.random.choice([360, 180, 120, 84, 60, 36, 12], n_samples),
    'Credit_History': np.random.choice([1, 0], n_samples, p=[0.8, 0.2]),
    'Property_Area': np.random.choice(['Urban', 'Semiurban', 'Rural'], n_samples)
}

df = pd.DataFrame(data)

# Generate Loan_Status based on logical rules
loan_status = []
for idx, row in df.iterrows():
    score = 0
    
    # Credit history is very important
    if row['Credit_History'] == 1:
        score += 40
    
    # Income factors
    total_income = row['ApplicantIncome'] + row['CoapplicantIncome']
    if total_income > 8000:
        score += 25
    elif total_income > 5000:
        score += 15
    
    # Loan amount vs income ratio
    loan_to_income_ratio = row['LoanAmount'] / (total_income / 100)
    if loan_to_income_ratio < 5:
        score += 20
    elif loan_to_income_ratio < 8:
        score += 10
    
    # Education
    if row['Education'] == 'Graduate':
        score += 10
    
    # Property area
    if row['Property_Area'] == 'Urban':
        score += 5
    
    # Married status
    if row['Married'] == 'Yes':
        score += 5
    
    # Add some randomness
    score += np.random.randint(-10, 10)
    
    # Determine loan status
    if score >= 60:
        loan_status.append('Y')
    else:
        loan_status.append('N')

df['Loan_Status'] = loan_status

# Save to CSV
df.to_csv('loan_data.csv', index=False)
print(f"Dataset created with {n_samples} samples")
print(f"Loan Approved: {loan_status.count('Y')} ({loan_status.count('Y')/n_samples*100:.1f}%)")
print(f"Loan Rejected: {loan_status.count('N')} ({loan_status.count('N')/n_samples*100:.1f}%)")
print("\nDataset saved to 'loan_data.csv'")
print("\nFirst 5 rows:")
print(df.head())
