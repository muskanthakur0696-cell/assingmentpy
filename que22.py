# Q21. Write a program to connect to a database and create a table.

import sqlite3

# Connect to database (creates file if it doesn't exist)
conn = sqlite3.connect("student.db")

# Create a cursor object
cursor = conn.cursor()

# Create a table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    course TEXT
)
""")

print("Table created successfully.")

# Commit changes and close connection
conn.commit()
conn.close()

conn = sqlite3.connect("student.db")
cursor = conn.cursor()

cursor.execute("INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
               ("Rahul", 20, "BCA"))

conn.commit()
conn.close()

import sqlite3

# Connect to database
conn = sqlite3.connect("student.db")
cursor = conn.cursor()

# Fetch all records from the table
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()

# Display data
print("Students Table Data:")
for row in rows:
    print(row)

# Close connection
conn.close()