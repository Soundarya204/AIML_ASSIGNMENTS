#Assignment for (18/03/2026)
#Assignment Name: Customer Segmentation

#Question:Perform K-Means clustering on a mall dataset and describe customer groups.


#Description:Use K-Means clustering to group customers based on features like income and spending score. Describe the characteristics of each cluster to understand different customer segments.

import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

data = {
    "Annual Income (k$)": [15, 16, 17, 60, 62, 65, 70, 72, 20, 25],
    "Spending Score (1-100)": [39, 81, 6, 55, 60, 65, 70, 75, 50, 40]
}

df = pd.DataFrame(data)
X = df[['Annual Income (k$)', 'Spending Score (1-100)']]

kmeans = KMeans(n_clusters=3, random_state=0)
df['Cluster'] = kmeans.fit_predict(X)

plt.scatter(X['Annual Income (k$)'], X['Spending Score (1-100)'], c=df['Cluster'], cmap='rainbow')
plt.xlabel("Income")
plt.ylabel("Spending Score")
plt.show()

print(df)


#Customer Groups 
#Cluster	Description
# 0	Low income, low spending → Budget customers
# 1	High income, high spending → Premium customers
# 2	High income, low spending → Careful spenders
# 3	Low income, high spending → Impulsive buyers
# 4	Average income and spending → Normal customers
