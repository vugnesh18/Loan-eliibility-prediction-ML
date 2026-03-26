from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
import pickle
import warnings
warnings.filterwarnings('ignore')

app = Flask(__name__)

# Load model and preprocessors
def load_model():
    with open('loan_model.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('label_encoders.pkl', 'rb') as f:
        label_encoders = pickle.load(f)
    with open('target_encoder.pkl', 'rb') as f:
        target_encoder = pickle.load(f)
    with open('scaler.pkl', 'rb') as f:
        scaler = pickle.load(f)
    with open('numerical_columns.pkl', 'rb') as f:
        numerical_columns = pickle.load(f)
    with open('categorical_columns.pkl', 'rb') as f:
        categorical_columns = pickle.load(f)
    return model, label_encoders, target_encoder, scaler, numerical_columns, categorical_columns

# Load model at startup
model, label_encoders, target_encoder, scaler, numerical_columns, categorical_columns = load_model()

def preprocess_input(data):
    """Preprocess the input data for prediction"""
    df = pd.DataFrame([data])
    
    # Encode categorical variables
    for col in categorical_columns:
        if col in df.columns:
            le = label_encoders[col]
            try:
                df[col] = le.transform(df[col])
            except ValueError:
                df[col] = 0
    
    # Scale numerical features
    df[numerical_columns] = scaler.transform(df[numerical_columns])
    
    return df

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get form data
        # Convert loan amount from lakhs to the model's expected format (thousands)
        # User enters in lakhs (e.g., 10 for 10,00,000), model expects in thousands
        loan_amount_lakhs = float(request.form['loan_amount'])
        loan_amount_thousands = loan_amount_lakhs * 100  # 1 lakh = 100 thousands
        
        data = {
            'Gender': request.form['gender'],
            'Married': request.form['married'],
            'Dependents': request.form['dependents'],
            'Education': request.form['education'],
            'Self_Employed': request.form['self_employed'],
            'ApplicantIncome': int(request.form['applicant_income']),
            'CoapplicantIncome': int(request.form['coapplicant_income']),
            'LoanAmount': loan_amount_thousands,
            'Loan_Amount_Term': int(request.form['loan_term']),
            'Credit_History': int(request.form['credit_history']),
            'Property_Area': request.form['property_area']
        }
        
        # Preprocess input
        processed_data = preprocess_input(data)
        
        # Make prediction
        prediction = model.predict(processed_data)[0]
        probability = model.predict_proba(processed_data)[0]
        
        # Prepare result
        result = {
            'approved': bool(prediction == 1),
            'confidence': float(probability[prediction] * 100),
            'applicant_data': data
        }
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    print("Starting Loan Eligibility Prediction Web Server...")
    print("Open your browser and go to: http://127.0.0.1:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)

# For production deployment on Render
# The app variable is used by gunicorn
