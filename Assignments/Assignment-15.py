#Assignment for (11/03/2026)
#Assignment Name: Customer Segmentation

#Question:Perform K-Means clustering on a mall dataset and describe customer groups.


#Description:This program uses K-Means clustering to group customers based on their income and spending score. It helps businesses understand different types of customers

import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# -------- Manual Mall Dataset --------
data = {
    "CustomerID": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Income": [15, 16, 17, 40, 42, 43, 70, 72, 73, 90],  # in $1000s
    "SpendingScore": [39, 81, 6, 77, 40, 76, 20, 94, 18, 85]  # score 1-100
}

df = pd.DataFrame(data)

# -------- Prepare data for clustering --------
X = df[['Income', 'SpendingScore']]

# -------- Apply K-Means --------
kmeans = KMeans(n_clusters=3, random_state=42)  # 3 customer groups
df['Cluster'] = kmeans.fit_predict(X)

print("Customer Segmentation Results:")
print(df)

# -------- Plot Clusters --------
plt.scatter(df['Income'], df['SpendingScore'], c=df['Cluster'], cmap='viridis')
plt.xlabel('Annual Income (k$)')
plt.ylabel('Spending Score (1-100)')
plt.title('Customer Segmentation using K-Means')
plt.show()

# -------- Insights --------
print("\nInsights:")
print("1. Customers with high income and high spending are likely loyal/high-value customers.")
print("2. Low income, low spending customers may be casual customers.")
print("3. Medium income and spending customers form the average group.")

#//Customer Groups ::
#Cluster 0: Low income, low spending → Budget customers
#Cluster 1: High income, high spending → Premium customers
#Cluster 2: High income, low spending → Careful spenders
#Cluster 3: Low income, high spending → Impulsive buyers
#Cluster 4: Average income and spending → Normal customers



