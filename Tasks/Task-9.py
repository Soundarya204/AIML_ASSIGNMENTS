# Task  for(06/03/2026)
# //Question:

# data = {

# }

# "cgpa": [7.5,6.2,8.1,5.9,7.8,6.5,8.5,7.0,6.8,8.2],

# "aptitude": [78,65,90,55,85,70,92,75,68,88],

# "projects": [3,2,4,1,3,2,5,3,2,4],

# "internship":[1,0,1,0,1,0,1,0,0,1],

# "communication":[7,6,8,5,8,6,9,7,6,8],

# "placed": [1,0,1,0,1,0,1,1,0,1]

#  Task Name: Loan Approval Prediction Model
# //Question:

# //Features:

# income
# credit_score
# loan_amount
# employment_years

# //Target:

# loan_approved (0/1)

# //Steps:

# create dataset
# train model
# evaluate accuracy
# predict new customer

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# -------- Dataset --------
data = {
    "income": [25000,30000,40000,50000,60000,70000,80000,90000],
    "credit_score": [600,650,700,720,750,780,800,820],
    "loan_amount": [10000,15000,20000,25000,30000,35000,40000,45000],
    "employment_years": [1,2,3,5,7,10,12,4],
    "loan_approved": [0,0,1,1,1,1,1,0]
}

df = pd.DataFrame(data)

# -------- Features & Target --------
X = df.drop("loan_approved", axis=1)
y = df["loan_approved"]

# -------- Train-Test Split --------
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)

# -------- Train Model --------
model = DecisionTreeClassifier()
model.fit(X_train, y_train)

# -------- Accuracy --------
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))

# -------- Predict New Customer --------
print("Prediction:", model.predict([[55000,730,22000,6]])[0])