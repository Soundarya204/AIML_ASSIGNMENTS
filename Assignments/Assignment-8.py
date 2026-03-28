#Assignment (26/02/2026)
#Assignment Name: Data Doctor

#Question:Clean  a dataset by handling missing values,remove duplicates,standardizing text and explain why cleaning matters

#Description:Improves data quality.

import pandas as pd
import numpy as np

# -------- Manual Dataset --------
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve", "Bob", "alice"],
    "Age": [25, 30, np.nan, 22, 28, 30, 25],
    "City": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "Los Angeles", "new york"]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# -------- 1. Handle Missing Values --------
# Fill missing Age with mean
df['Age'].fillna(df['Age'].mean(), inplace=True)

# -------- 2. Remove Duplicates --------
df.drop_duplicates(inplace=True)

# -------- 3. Standardize Text --------
# Capitalize names and cities
df['Name'] = df['Name'].str.title()
df['City'] = df['City'].str.title()

print("\nCleaned Dataset:")
print(df)

# -------- 4. Why cleaning matters --------
print("\nExplanation:")
print("1. Missing values are filled to avoid errors in analysis.")
print("2. Duplicates removed to ensure data accuracy.")
print("3. Text standardized to maintain consistency for queries and reporting.")
print("4. Clean data improves model performance and decision making.")

# Missing values → filled with "Unknown"
# Duplicates → removed
# Text cleaned → converted to lowercase

#Why cleaning is important

# 1.Makes data correct
# 2.Avoids errors
# 3.Gives better results

