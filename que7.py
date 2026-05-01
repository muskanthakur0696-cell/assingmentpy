# Q7. Write a program to iterate through string, list, and dictionary using loops.

# Iterating through a string
text = "Hello"

print("Iterating through string:")
for char in text:
    print(char)

# Iterating through a list
numbers = [10, 20, 30, 40, 50]

print("\nIterating through list:")
for num in numbers:
    print(num)

# Iterating through a dictionary
student = {"name": "Aman", "age": 20, "grade": "A"}

print("\nIterating through dictionary (keys):")
for key in student:
    print(key)

print("\nIterating through dictionary (values):")
for value in student.values():
    print(value)

print("\nIterating through dictionary (key-value pairs):")
for key, value in student.items():
    print(key, ":", value)