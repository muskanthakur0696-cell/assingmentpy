# Q31. Write a program combining numpy, pandas, and matplotlib for simple data analysis.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Generate random data using NumPy
np.random.seed(0)
data = np.random.randint(50, 100, size=10)

# Step 2: Create pandas DataFrame
df = pd.DataFrame({
    'Student': ['S1','S2','S3','S4','S5','S6','S7','S8','S9','S10'],
    'Marks': data
})

print("Data:\n", df)

# Step 3: Basic Analysis using pandas
print("\nAverage Marks:", df['Marks'].mean())
print("Maximum Marks:", df['Marks'].max())
print("Minimum Marks:", df['Marks'].min())

# Step 4: Plot using Matplotlib

# Line Graph
plt.figure(figsize=(8, 5))
plt.plot(df['Student'], df['Marks'], marker='o', color='blue')
plt.title("Student Marks (Line Graph)")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.grid(True)
plt.show()

# Bar Graph
plt.figure(figsize=(8, 5))
plt.bar(df['Student'], df['Marks'], color='orange')
plt.title("Student Marks (Bar Graph)")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()