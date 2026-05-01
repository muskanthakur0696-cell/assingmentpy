# Q28. Write a program using pandas to read a CSV file and perform basic analysis.

import pandas as pd

# Read CSV file
# Replace 'data.csv' with your file name
df = pd.read_csv(r'C:\Users\SK\Desktop\data|data\data.csv')

# Display first 5 rows
print("First 5 rows:")
print(df.head())

# Display basic information about dataset
print("\nDataset Info:")
print(df.info())

# Display summary statistics
print("\nSummary Statistics:")
print(df.describe())

# Check for missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Display column names
print("\nColumn Names:")
print(df.columns)

# Example: value counts of a column (replace 'column_name')
# print(df['column_name'].value_counts())