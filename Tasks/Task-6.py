# Task for (27/02/2026)
# Task Name: KNN Classifier on Breast Cancer Dataset
# //Question:

# //Use:
# from sklearn.datasets import load_breast_cancer

# //Steps:

# Train KNN classifier
# Try different K values (1–15)
# Plot Accuracy vs K
# Try Euclidean vs Manhattan
# Compare results
# Explain why accuracy changes with K

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# -------- Load Dataset --------
data = load_breast_cancer()
X = data.data
y = data.target

# -------- Train-Test Split --------
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# -------- Try Different K Values --------
k_values = range(1, 16)
accuracy_euclidean = []
accuracy_manhattan = []

for k in k_values:
    # Euclidean Distance
    knn_euc = KNeighborsClassifier(n_neighbors=k, metric='euclidean')
    knn_euc.fit(X_train, y_train)
    y_pred_euc = knn_euc.predict(X_test)
    accuracy_euclidean.append(accuracy_score(y_test, y_pred_euc))

    # Manhattan Distance
    knn_man = KNeighborsClassifier(n_neighbors=k, metric='manhattan')
    knn_man.fit(X_train, y_train)
    y_pred_man = knn_man.predict(X_test)
    accuracy_manhattan.append(accuracy_score(y_test, y_pred_man))

# -------- Plot Accuracy vs K --------
plt.plot(k_values, accuracy_euclidean, marker='o', label='Euclidean')
plt.plot(k_values, accuracy_manhattan, marker='s', label='Manhattan')
plt.xlabel("K Value")
plt.ylabel("Accuracy")
plt.title("Accuracy vs K (KNN)")
plt.legend()
plt.grid()
plt.show()

# -------- Best Results --------
print("Best Euclidean Accuracy:", max(accuracy_euclidean))
print("Best Manhattan Accuracy:", max(accuracy_manhattan))

# // Explanation :
# KNN model is trained with values of K from 1 to 15
# Accuracy is calculated for each K
# Graph shows how accuracy changes with K
# Euclidean and Manhattan distances are compared