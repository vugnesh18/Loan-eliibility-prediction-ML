import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import pickle
import warnings
warnings.filterwarnings('ignore')

# Load dataset
df = pd.read_csv('loan_data.csv')
print("Dataset loaded successfully!")
print(f"Total samples: {len(df)}")
print(f"Features: {df.shape[1] - 2}")  # Exclude Applicant_ID and Loan_Status

# Drop Applicant_ID as it's not a feature
df = df.drop('Applicant_ID', axis=1)

# Handle missing values if any
print(f"\nMissing values:\n{df.isnull().sum()}")

# Separate features and target
X = df.drop('Loan_Status', axis=1)
y = df['Loan_Status']

# Encode categorical variables
label_encoders = {}
categorical_columns = ['Gender', 'Married', 'Dependents', 'Education', 'Self_Employed', 'Property_Area']

for col in categorical_columns:
    le = LabelEncoder()
    X[col] = le.fit_transform(X[col])
    label_encoders[col] = le

# Encode target variable
target_encoder = LabelEncoder()
y = target_encoder.fit_transform(y)

print("\nCategorical variables encoded:")
for col in categorical_columns:
    print(f"  {col}: {label_encoders[col].classes_}")
print(f"  Loan_Status: {target_encoder.classes_}")

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

print(f"\nTraining set size: {len(X_train)}")
print(f"Test set size: {len(X_test)}")

# Scale numerical features
scaler = StandardScaler()
numerical_columns = ['ApplicantIncome', 'CoapplicantIncome', 'LoanAmount', 'Loan_Amount_Term']
X_train[numerical_columns] = scaler.fit_transform(X_train[numerical_columns])
X_test[numerical_columns] = scaler.transform(X_test[numerical_columns])

# Train the model
print("\nTraining Random Forest Classifier...")
model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
print(f"\nModel Accuracy: {accuracy * 100:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=['Not Approved', 'Approved']))

print("\nConfusion Matrix:")
cm = confusion_matrix(y_test, y_pred)
print(f"                 Predicted")
print(f"                 No    Yes")
print(f"Actual    No   [{cm[0][0]:3d}]  [{cm[0][1]:3d}]")
print(f"         Yes   [{cm[1][0]:3d}]  [{cm[1][1]:3d}]")

# Feature importance
print("\nFeature Importance:")
feature_importance = pd.DataFrame({
    'Feature': X.columns,
    'Importance': model.feature_importances_
}).sort_values('Importance', ascending=False)
print(feature_importance.to_string(index=False))

# Save the model and preprocessors
print("\nSaving model and preprocessors...")
with open('loan_model.pkl', 'wb') as f:
    pickle.dump(model, f)

with open('label_encoders.pkl', 'wb') as f:
    pickle.dump(label_encoders, f)

with open('target_encoder.pkl', 'wb') as f:
    pickle.dump(target_encoder, f)

with open('scaler.pkl', 'wb') as f:
    pickle.dump(scaler, f)

with open('numerical_columns.pkl', 'wb') as f:
    pickle.dump(numerical_columns, f)

with open('categorical_columns.pkl', 'wb') as f:
    pickle.dump(categorical_columns, f)

print("Model saved as 'loan_model.pkl'")
print("All preprocessors saved successfully!")
print("\nModel training completed!")
