# Q18. Write a program to write and append data to a file.

# Write mode
file = open("student.txt", "w")
file.write("This file is created using write mode.\n")
file.close()

print("Data written successfully")

# Append mode
file = open("student.txt", "a")
file.write("This line is added using append mode.\n")
file.close()

print("Data appended successfully")

# Read mode
file = open("student.txt", "r")
print("\nFinal File Content:")
print(file.read())
file.close()