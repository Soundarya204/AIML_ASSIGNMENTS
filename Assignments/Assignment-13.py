#Assignment  for (09/03/2026)
#Assignment Name: House Price Predictor

#Question:Train a Linear Regression model, predict prices, and test with new input.

#Description:program uses Linear Regression to predict house prices based on house size (in square feet). It trains a model using sample data and predicts price for a new input.

import numpy as np
from sklearn.linear_model import LinearRegression

# -------- Training Data --------
# House size in square feet (Feature)
X = np.array([[1000], [1500], [2000], [2500], [3000]])

# House price in lakhs (Label)
y = np.array([20, 30, 40, 50, 60])

# -------- Model --------
model = LinearRegression()
model.fit(X, y)

# -------- Prediction --------
new_size = float(input("Enter house size (sq ft): "))
predicted_price = model.predict([[new_size]])

print("Predicted House Price:", predicted_price[0], "lakhs")


#Explanation:: 
#Feature (X): House size (sq ft)
#Label (y): House price
#The model learns the relationship between size and price.
#As size increases, price also increases (linear relationship).
#The model predicts price for new house size input.