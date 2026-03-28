# Task for (04/03/2026)
# Project: Loan Approval Predictor
# //Question:

# //Dataset columns:

# Income
# Credit Score
# Age
# Loan Amount
# Employment Years

# //Steps:

# Load dataset
# Train Decision Tree
# Train Random Forest
# Compare accuracy
# Show feature importance
# Save model using pickle

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import pickle

# -------- Create Manual Dataset --------
data = {
    "Income": [25000, 30000, 40000, 50000, 60000, 70000, 80000, 90000, 100000, 120000],
    "Credit_Score": [600, 650, 700, 720, 750, 780, 800, 820, 850, 900],
    "Age": [22, 25, 30, 35, 40, 45, 50, 28, 32, 38],
    "Loan_Amount": [10000, 15000, 20000, 25000, 30000, 35000, 40000, 18000, 22000, 27000],
    "Employment_Years": [1, 2, 3, 5, 7, 10, 12, 4, 6, 8],
    "Approved": [0, 0, 1, 1, 1, 1, 1, 0, 1, 1]  # 0 = No, 1 = Yes
}

df = pd.DataFrame(data)

# -------- Features & Label --------
X = df.drop("Approved", axis=1)
y = df["Approved"]

# -------- Train-Test Split --------
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# -------- Decision Tree --------
dt_model = DecisionTreeClassifier()
dt_model.fit(X_train, y_train)
dt_pred = dt_model.predict(X_test)
dt_acc = accuracy_score(y_test, dt_pred)

# -------- Random Forest --------
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)
rf_pred = rf_model.predict(X_test)
rf_acc = accuracy_score(y_test, rf_pred)

# -------- Compare Accuracy --------
print("Decision Tree Accuracy:", round(dt_acc, 2))
print("Random Forest Accuracy:", round(rf_acc, 2))

# -------- Feature Importance --------
importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": rf_model.feature_importances_
}).sort_values(by="Importance", ascending=False)

print("\nFeature Importance:\n", importance)

# -------- Save Model using Pickle --------
with open("loan_model.pkl", "wb") as file:
    pickle.dump(rf_model, file)

print("\nModel saved successfully as loan_model.pkl")

# // Explanation :
# Dataset created manually
# Decision Tree and Random Forest models are trained
# Accuracy of both models is compared
# Random Forest usually performs better
# Feature importance shows which factor affects loan approval most
# Model is saved using pickle for future use