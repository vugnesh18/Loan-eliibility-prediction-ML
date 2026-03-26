import pandas as pd
import numpy as np
import pickle
import warnings
warnings.filterwarnings('ignore')

def load_model():
    """Load the trained model and preprocessors"""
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

def get_valid_input(prompt, valid_options=None, input_type=str, min_val=None, max_val=None):
    """Get valid input from user"""
    while True:
        try:
            user_input = input(prompt).strip()
            
            if not user_input:
                print("Input cannot be empty. Please try again.")
                continue
            
            if valid_options and user_input not in valid_options:
                print(f"Invalid input. Please enter one of: {', '.join(valid_options)}")
                continue
            
            if input_type == int:
                user_input = int(user_input)
                if min_val is not None and user_input < min_val:
                    print(f"Value must be at least {min_val}. Please try again.")
                    continue
                if max_val is not None and user_input > max_val:
                    print(f"Value must be at most {max_val}. Please try again.")
                    continue
            elif input_type == float:
                user_input = float(user_input)
                if min_val is not None and user_input < min_val:
                    print(f"Value must be at least {min_val}. Please try again.")
                    continue
                if max_val is not None and user_input > max_val:
                    print(f"Value must be at most {max_val}. Please try again.")
                    continue
            
            return user_input
        except ValueError:
            print(f"Invalid input. Please enter a valid {input_type.__name__}.")

def get_applicant_data():
    """Collect applicant information from user"""
    print("\n" + "=" * 60)
    print("       LOAN ELIGIBILITY PREDICTION SYSTEM")
    print("=" * 60)
    print("\nPlease enter the applicant details:\n")
    
    data = {}
    
    # Gender
    data['Gender'] = get_valid_input(
        "Gender (Male/Female): ",
        valid_options=['Male', 'Female']
    )
    
    # Married
    data['Married'] = get_valid_input(
        "Married (Yes/No): ",
        valid_options=['Yes', 'No']
    )
    
    # Dependents
    data['Dependents'] = get_valid_input(
        "Number of Dependents (0/1/2/3+): ",
        valid_options=['0', '1', '2', '3+']
    )
    
    # Education
    data['Education'] = get_valid_input(
        "Education (Graduate/Not Graduate): ",
        valid_options=['Graduate', 'Not Graduate']
    )
    
    # Self Employed
    data['Self_Employed'] = get_valid_input(
        "Self Employed (Yes/No): ",
        valid_options=['Yes', 'No']
    )
    
    # Applicant Income
    data['ApplicantIncome'] = get_valid_input(
        "Applicant Monthly Income (in $): ",
        input_type=int,
        min_val=0
    )
    
    # Coapplicant Income
    data['CoapplicantIncome'] = get_valid_input(
        "Co-applicant Monthly Income (in $, enter 0 if none): ",
        input_type=int,
        min_val=0
    )
    
    # Loan Amount
    data['LoanAmount'] = get_valid_input(
        "Loan Amount (in thousands, e.g., 120 for $120,000): ",
        input_type=int,
        min_val=1,
        max_val=1000
    )
    
    # Loan Amount Term
    print("\nLoan Term Options:")
    print("  360 = 30 years")
    print("  180 = 15 years")
    print("  120 = 10 years")
    print("  84  = 7 years")
    print("  60  = 5 years")
    print("  36  = 3 years")
    print("  12  = 1 year")
    data['Loan_Amount_Term'] = get_valid_input(
        "Loan Amount Term (in months): ",
        input_type=int,
        valid_options=['360', '180', '120', '84', '60', '36', '12']
    )
    
    # Credit History
    data['Credit_History'] = get_valid_input(
        "Credit History (1 = Good/Has credit history, 0 = No/Bad credit history): ",
        valid_options=['0', '1']
    )
    data['Credit_History'] = int(data['Credit_History'])
    
    # Property Area
    data['Property_Area'] = get_valid_input(
        "Property Area (Urban/Semiurban/Rural): ",
        valid_options=['Urban', 'Semiurban', 'Rural']
    )
    
    return data

def preprocess_input(data, label_encoders, scaler, numerical_columns, categorical_columns):
    """Preprocess the input data for prediction"""
    # Convert to DataFrame
    df = pd.DataFrame([data])
    
    # Encode categorical variables
    for col in categorical_columns:
        if col in df.columns:
            le = label_encoders[col]
            try:
                df[col] = le.transform(df[col])
            except ValueError as e:
                print(f"Warning: Unknown category in {col}. Using default encoding.")
                df[col] = 0
    
    # Scale numerical features
    df[numerical_columns] = scaler.transform(df[numerical_columns])
    
    return df

def display_result(prediction, probability, data):
    """Display the prediction result"""
    print("\n" + "=" * 60)
    print("           LOAN APPLICATION RESULT")
    print("=" * 60)
    
    # Display applicant summary
    print("\n--- Applicant Summary ---")
    print(f"Gender:           {data['Gender']}")
    print(f"Married:          {data['Married']}")
    print(f"Dependents:       {data['Dependents']}")
    print(f"Education:        {data['Education']}")
    print(f"Self Employed:    {data['Self_Employed']}")
    print(f"Applicant Income: ${data['ApplicantIncome']:,}")
    print(f"Coapplicant Income: ${data['CoapplicantIncome']:,}")
    print(f"Total Income:     ${data['ApplicantIncome'] + data['CoapplicantIncome']:,}")
    print(f"Loan Amount:      ${data['LoanAmount'] * 1000:,}")
    print(f"Loan Term:        {data['Loan_Amount_Term']} months")
    print(f"Credit History:   {'Good' if data['Credit_History'] == 1 else 'No/Bad'}")
    print(f"Property Area:    {data['Property_Area']}")
    
    # Display prediction
    print("\n" + "-" * 60)
    if prediction == 1:  # Approved
        print("\n  RESULT: LOAN APPROVED")
        print(f"  Confidence: {probability * 100:.2f}%")
        print("\n  Congratulations! The applicant is eligible for the loan.")
    else:  # Not Approved
        print("\n  RESULT: LOAN NOT APPROVED")
        print(f"  Confidence: {(1 - probability) * 100:.2f}%")
        print("\n  Unfortunately, the applicant does not meet the eligibility criteria.")
    print("-" * 60)
    print("=" * 60)

def main():
    """Main function"""
    try:
        # Load model and preprocessors
        print("Loading model...")
        model, label_encoders, target_encoder, scaler, numerical_columns, categorical_columns = load_model()
        print("Model loaded successfully!")
    except FileNotFoundError as e:
        print(f"Error: Model files not found. Please run train_model.py first.")
        print(f"Details: {e}")
        return
    except Exception as e:
        print(f"Error loading model: {e}")
        return
    
    while True:
        # Get applicant data
        data = get_applicant_data()
        
        # Preprocess input
        processed_data = preprocess_input(data, label_encoders, scaler, numerical_columns, categorical_columns)
        
        # Make prediction
        prediction = model.predict(processed_data)[0]
        probability = model.predict_proba(processed_data)[0][prediction]
        
        # Display result
        display_result(prediction, probability, data)
        
        # Ask if user wants to check another applicant
        print("\n")
        again = get_valid_input(
            "Do you want to check another applicant? (Yes/No): ",
            valid_options=['Yes', 'No']
        )
        
        if again == 'No':
            print("\nThank you for using the Loan Eligibility Prediction System!")
            print("Goodbye!")
            break
        print("\n")

if __name__ == "__main__":
    main()
