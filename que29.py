# Q29. Write a program using pandas to filter and group data.

import pandas as pd

# Sample data
data = {
    'Name': ['Amit', 'Riya', 'John', 'Sara', 'Raj', 'Neha'],
    'Department': ['IT', 'HR', 'IT', 'Finance', 'HR', 'Finance'],
    'Salary': [60000, 45000, 70000, 50000, 55000, 65000]
}

# Create DataFrame
df = pd.DataFrame(data)

# Step 1: Filter data (Salary > 50000)
filtered_df = df[df['Salary'] > 50000]

print("Filtered Data:")
print(filtered_df)

# Step 2: Group by Department and calculate average salary
grouped_df = filtered_df.groupby('Department')['Salary'].mean()

print("\nAverage Salary by Department:")
print(grouped_df)