# Q30. Write a program using matplotlib to plot line and bar graphs.

import matplotlib.pyplot as plt

# Sample data
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
sales = [200, 250, 300, 280, 350]

# ---- Line Graph ----
plt.figure(figsize=(8, 5))
plt.plot(months, sales, marker='o', color='blue')
plt.title("Monthly Sales - Line Graph")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.grid(True)
plt.show()

# ---- Bar Graph ----
plt.figure(figsize=(8, 5))
plt.bar(months, sales, color='green')
plt.title("Monthly Sales - Bar Graph")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()