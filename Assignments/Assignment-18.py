#Assignment for (19/03/2026)
#Assignment Name: Mini Project Proposal

#Question: Submit a 1-page proposal with problem, dataset, algorithm, expected output.
#Description: Describe a small ML/AI project idea with dataset, algorithm, and expected results

#//Mini Project Proposal

#//Project Title: Student Performance Predictor

#//Problem Statement:
#Predict students’ final exam scores based on their study hours, attendance, previous grades, and participation in assignments. This will help identify students who need extra support and provide personalized learning guidance.

#//Dataset:

# 1. Features:
#Study Hours per week (numeric)
#Attendance percentage (numeric)
#Assignment scores (numeric)
#Participation in class activities (categorical: High, Medium, Low)

# 2. Label:
#Final Exam Score (numeric, 0–100)

# 3. Source:
#Data can be collected from class records or generated manually for simulation.

# 4. Algorithm:

#Linear Regression to predict final scores based on numeric features.

# 5. Optional: Decision Tree or Random Forest if we want to handle non-linear relationships or include categorical variables.

# 6. Expected Output:

#Predicted final exam scores for each student.
#Identification of students who may need extra support.
#Visualization of relationships between study hours, attendance, and scores (scatter plots, bar charts).

# 7. Additional Notes:

#Preprocessing may include handling missing values, normalizing numeric features, and encoding categorical features.
#Evaluation metrics: Mean Absolute Error (MAE), Root Mean Squared Error (RMSE).


import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error

# -------- Manual Dataset --------
data = {
    "Student": ["Alice", "Bob", "Charlie", "David", "Eve", "Frank", "Grace", "Hannah", "Ivan", "Julia"],
    "StudyHours": [5, 6, 7, 4, 3, 8, 6, 5, 7, 9],
    "Attendance": [90, 85, 95, 80, 70, 100, 88, 92, 96, 98],
    "AssignmentScore": [80, 75, 85, 70, 60, 90, 78, 82, 88, 95],
    "FinalScore": [85, 80, 88, 75, 65, 95, 82, 86, 90, 98]
}

df = pd.DataFrame(data)

# -------- Features & Label --------
X = df[["StudyHours", "Attendance", "AssignmentScore"]]
y = df["FinalScore"]

# -------- Split Data for Training and Testing --------
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# -------- Linear Regression Model --------
model = LinearRegression()
model.fit(X_train, y_train)

# -------- Predictions --------
y_pred = model.predict(X_test)

# -------- Display Results --------
results = pd.DataFrame({
    "Student": df.loc[y_test.index, "Student"],
    "ActualScore": y_test,
    "PredictedScore": y_pred.round(2)
})
print("Predicted vs Actual Scores:")
print(results)

# -------- Model Evaluation --------
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
print(f"\nModel Evaluation:\nMean Absolute Error (MAE): {mae:.2f}\nMean Squared Error (MSE): {mse:.2f}")