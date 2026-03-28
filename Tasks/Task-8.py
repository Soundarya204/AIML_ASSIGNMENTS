# Task for (05/03/2026)
# Task Name: Mall Customer Segmentation
# //Question:

# Create dataset with:

# Age
# Annual Income
# Spending Score

# //Steps:

# Create dataframe
# Apply KMeans
# Plot clusters
# Display centroids

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# -------- Create Dataset --------
data = {
    "Age": [18, 22, 25, 30, 35, 40, 45, 50, 28, 32],
    "Annual_Income": [15, 20, 25, 40, 60, 80, 90, 100, 35, 50],
    "Spending_Score": [80, 70, 60, 50, 40, 30, 20, 10, 65, 55]
}

df = pd.DataFrame(data)

# -------- Apply KMeans --------
X = df[["Annual_Income", "Spending_Score"]]
kmeans = KMeans(n_clusters=3, random_state=42)
df["Cluster"] = kmeans.fit_predict(X)

# -------- Plot Clusters --------
plt.scatter(df["Annual_Income"], df["Spending_Score"], c=df["Cluster"])
plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.title("Mall Customer Segmentation")
plt.show()

# -------- Display Centroids --------
print("Centroids:")
print(kmeans.cluster_centers_)

# // Explanation 
# Dataset created manually
# KMeans clustering groups customers into 3 clusters
# Graph shows customer segments
# Centroids represent the center of each group