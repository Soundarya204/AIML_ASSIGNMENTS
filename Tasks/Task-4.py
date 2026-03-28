# Task for (21/02/2026)
# Task Name: Student Performance Prediction

#// Question:

#// Create dataset manually with:

# Hours studied
# Sleep hours
# Previous score
# Final score

# //Tasks:

# Identify feature & label
# Split into train-test (70-30)
# Train Linear Regression
# Print MAE, MSE, R²
# Comment whether model is good or bad

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# -------- Create Manual Dataset --------
data = {
    "Hours_Studied": [2, 3, 4, 5, 6, 7, 8, 9, 10, 5],
    "Sleep_Hours": [7, 6, 6, 5, 5, 6, 7, 6, 5, 7],
    "Previous_Score": [50, 55, 60, 65, 70, 75, 80, 85, 90, 68],
    "Final_Score": [55, 60, 65, 70, 75, 80, 85, 90, 95, 72]
}

df = pd.DataFrame(data)

# -------- Identify Features & Label --------
X = df[["Hours_Studied", "Sleep_Hours", "Previous_Score"]]  # Features
y = df["Final_Score"]  # Label

print("Features:\n", X.head())
print("\nLabel:\n", y.head())

# -------- Train-Test Split (70-30) --------
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# -------- Train Linear Regression --------
model = LinearRegression()
model.fit(X_train, y_train)

# -------- Prediction --------
y_pred = model.predict(X_test)

# -------- Evaluation --------
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nMAE:", round(mae, 2))
print("MSE:", round(mse, 2))
print("R² Score:", round(r2, 2))

# -------- Model Comment --------
if r2 > 0.8:
    print("Model is GOOD.")
else:
    print("Model is NOT GOOD.")


#//Explanation:
# Features: Hours_Studied, Sleep_Hours, Previous_Score
# Label: Final_Score
# Data split into 70% training and 30% testing
# Linear Regression model is trained
# Evaluated using MAE, MSE, and R²
# Model performance is judged based on R² score