#Assignment  for (28/02/2026)

#Assignment Name : Storytelling with Graphs

#Description : Create bar chart, pie chart, histogram and write a short data story explaining trends..

import matplotlib.pyplot as plt

# Sample data
categories = ["A", "B", "C", "D"]
values = [10, 25, 15, 40]

# -------- Bar Chart --------
plt.figure()
plt.bar(categories, values)
plt.title("Bar Chart")
plt.xlabel("Categories")
plt.ylabel("Values")
plt.show()

# -------- Pie Chart --------
plt.figure()
plt.pie(values, labels=categories, autopct="%1.1f%%")
plt.title("Pie Chart")
plt.show()

# -------- Histogram --------
plt.figure()
plt.hist(values)
plt.title("Histogram")
plt.xlabel("Values")
plt.ylabel("Frequency")
plt.show()


#Short data story

#The data shows that category D has the highest value, while category A has the lowest. The bar chart clearly compares all categories, the pie chart shows the percentage contribution of each category, and the histogram shows the distribution of values. Overall, the trend indicates that values are increasing from A to D.