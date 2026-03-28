#Assignment  for (03/03/2026)

#Assignment Name: Build Your First Dataset

#Question:Create a dataset (e.g., study hours vs marks), identify features & labels, and predict relationship.


#Description:This program creates a simple dataset and uses Linear Regression to predict marks based on study hours.

import numpy as np
from sklearn.linear_model import LinearRegression

# -------- Dataset --------
# Study hours (Feature)
X = np.array([[1], [2], [3], [4], [5]])

# Marks (Label)
y = np.array([30, 40, 50, 60, 70])

# -------- Model --------
model = LinearRegression()
model.fit(X, y)

# -------- Prediction --------
predicted = model.predict([[6]])

print("Feature (X): Study Hours")
print("Label (y): Marks")
print("Predicted marks for 6 hours:", predicted[0])  
