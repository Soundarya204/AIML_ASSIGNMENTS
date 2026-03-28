# Task for (23/02/2026)
# Task Name: Car Price Prediction (Multiple Features)
# //Question:

# //Dataset features:

# Engine Size
# Mileage
# Age
# Price

# //Steps:

# Create DataFrame
# Train model
# Predict price for:
# Engine = 1500
# Mileage = 20
# Age = 3
# Print coefficients
# Interpret which feature impacts price most

import pandas as pd
from sklearn.linear_model import LinearRegression

# -------- Create Dataset --------
data = {
    "Engine_Size": [1000, 1200, 1500, 1800, 2000],
    "Mileage": [25, 22, 20, 18, 15],
    "Age": [5, 4, 3, 2, 1],
    "Price": [300000, 400000, 500000, 650000, 800000]
}

df = pd.DataFrame(data)

# -------- Features & Label --------
X = df[["Engine_Size", "Mileage", "Age"]]
y = df["Price"]

# -------- Train Model --------
model = LinearRegression()
model.fit(X, y)

# -------- Predict --------
predicted_price = model.predict([[1500, 20, 3]])
print("Predicted Price:", int(predicted_price[0]))

# -------- Coefficients --------
coefficients = pd.DataFrame({
    "Feature": ["Engine_Size", "Mileage", "Age"],
    "Coefficient": model.coef_
})
print("\nCoefficients:\n", coefficients)

# -------- Interpretation --------
max_feature = coefficients.loc[coefficients["Coefficient"].abs().idxmax()]
print("\nMost Impactful Feature:", max_feature["Feature"])

# //Explanation
# DataFrame is created manually
# Linear Regression model is trained
# Price is predicted for given values
# Coefficients show impact of each feature
# Feature with highest coefficient → most important