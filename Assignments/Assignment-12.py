#Assignment for (07/03/2026)
#Assignment Name: KNN in Real Life

#Question:Explain Netflix-like recommendations using KNN and create a small similarity example.


#Description:KNN (K-Nearest Neighbors) recommends items by finding users/items with similar preferences. Platforms like Netflix suggest movies based on what similar users like.

from sklearn.neighbors import NearestNeighbors
import numpy as np

# -------- Sample Data --------
# Rows = Users, Columns = Movie ratings
# Movies: Action, Comedy, Drama
data = np.array([
    [5, 1, 2],  # User 1
    [4, 1, 2],  # User 2
    [1, 5, 4],  # User 3
    [1, 4, 5]   # User 4
])

# -------- KNN Model --------
model = NearestNeighbors(n_neighbors=2, metric='euclidean')
model.fit(data)

# -------- New User --------
new_user = np.array([[5, 1, 1]])

# Find similar users
distance, index = model.kneighbors(new_user)

print("Nearest Users Index:", index)
print("Distance:", distance)