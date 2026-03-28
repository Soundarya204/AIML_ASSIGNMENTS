#Assignment  for (24/02/2026)
#Assignment Name: Dataset Detective

#Question:Load dataset and analyze it.


#Description:Displays rows and checks missing values.

import pandas as pd
import numpy as np

# -------- Manual Dataset --------
data = {
    "Student": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "Math": [85, 90, np.nan, 70, 60],
    "Science": [95, np.nan, 80, 75, 65],
    "English": [80, 85, 90, np.nan, 70],
    "Hours_Studied": [5, 6, 7, 4, 3]
}

# Create DataFrame
df = pd.DataFrame(data)

# -------- Display Top Rows --------
print("Top rows of the dataset:")
print(df.head())

# -------- Check Missing Values --------
print("\nMissing values in each column:")
print(df.isnull().sum())

# -------- Additional Analysis (Optional) --------
print("\nHighest values in each numeric column:")
print(df.max(numeric_only=True))

print("\n5 Insights from the dataset:")
print("1. Average Math score:", df['Math'].mean())
print("2. Highest Science score by student:", df.loc[df['Science'].idxmax()]['Student'])
print("3. Total hours studied by all students:", df['Hours_Studied'].sum())
print("4. Missing values indicate incomplete data that may need cleaning")
print("5. English scores range from", df['English'].min(), "to", df['English'].max())