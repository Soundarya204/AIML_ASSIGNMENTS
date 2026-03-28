#Task for 18/2/26
# Sales Analysis Report
# Task Name: Sales Analysis Report

# //Question: Create your own dataset with month, revenue, marketing spend, profit.
# Tasks:

# 1. Line plot for revenue trend
# 2. Scatter plot between marketing spend and profit
# 3. Correlation map
# 4. Write insights

# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------- Create Dataset --------
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "Revenue": [5000, 7000, 6500, 8000, 9000, 8500, 9500, 10000, 10500, 11000, 11500, 12000],
    "Marketing_Spend": [1000, 1200, 1100, 1300, 1500, 1400, 1600, 1700, 1800, 1900, 2000, 2100],
    "Profit": [4000, 5800, 5400, 6700, 7500, 7100, 7900, 8300, 8700, 9100, 9500, 9900]
}

df = pd.DataFrame(data)

# -------- Display Dataset --------
print("Sales Dataset:")
print(df)

# -------- Line Plot: Revenue Trend --------
plt.figure(figsize=(10,5))
plt.plot(df["Month"], df["Revenue"], marker='o', color='blue', linewidth=2)
plt.title("Revenue Trend Over Months")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()

# -------- Scatter Plot: Marketing Spend vs Profit --------
plt.figure(figsize=(8,5))
plt.scatter(df["Marketing_Spend"], df["Profit"], color='green', s=100)
plt.title("Marketing Spend vs Profit")
plt.xlabel("Marketing Spend")
plt.ylabel("Profit")
plt.grid(True)
plt.show()

# -------- Correlation Map --------
plt.figure(figsize=(6,5))
sns.heatmap(df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Map")
plt.show()

# -------- Insights --------
print("\nInsights from the graphs:")
print("1. Revenue shows a steady increasing trend over the months, peaking in December.")
print("2. Scatter plot shows a positive relationship between marketing spend and profit; higher marketing spend generally leads to higher profit.")
print("3. Correlation map confirms this: revenue and profit have strong positive correlation (0.99), marketing spend is moderately correlated with profit (0.97).")

