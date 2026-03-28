#Task for 13/2/26
# Task Name: Temperature Analysis Using NumPy

# Description:
# This task involves creating a NumPy array from a list of temperatures (in Celsius) and performing basic analysis. You will practice using NumPy for array creation, basic statistics (max, min, mean), and slicing arrays.

# //Question:
# Write a Python program to:

# Convert the following temperature list into a NumPy array: [28, 32, 30, 37, 36, 38]
# Print the maximum temperature.
# Print the minimum temperature.
# Calculate and print the average temperature.
# Display the temperatures of the last 3 days.

# Import NumPy library
import numpy as np

# Step 1: Create a list of temperatures
temperature_list = [28, 32, 30, 37, 36, 38]

# Step 2: Convert list to NumPy array
temperature_array = np.array(temperature_list)

# Step 3: Print maximum temperature
max_temp = np.max(temperature_array)
print(f"Maximum Temperature: {max_temp}°C")

# Step 4: Print minimum temperature
min_temp = np.min(temperature_array)
print(f"Minimum Temperature: {min_temp}°C")

# Step 5: Calculate average temperature
avg_temp = np.mean(temperature_array)
print(f"Average Temperature: {avg_temp:.2f}°C")

# Step 6: Display last 3 days' temperatures
last_three_days = temperature_array[-3:]
print(f"Last 3 Days Temperatures: {last_three_days}")