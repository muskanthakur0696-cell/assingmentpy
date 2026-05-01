# Q17. Write a program to read contents of a file using read(), readline(), and readlines().

# Open the file in read mode
file = open("student.txt", "r")

# -------- Using read() --------
print("Using read():")
content = file.read()
print(content)

# Move file pointer to beginning
file.seek(0)

# -------- Using readline() --------
print("\nUsing readline():")
line1 = file.readline()
line2 = file.readline()
print("First line:", line1, end="")
print("Second line:", line2, end="")

# Move file pointer to beginning again
file.seek(0)

# -------- Using readlines() --------
print("\n\nUsing readlines():")
lines = file.readlines()
print(lines)

# Close the file
file.close()