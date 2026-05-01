# Q15. Write a program using built-in functions on list, string, and dictionary.

# -------- LIST OPERATIONS --------
numbers = [10, 5, 20, 15, 5]

print("List:", numbers)
print("Length of list:", len(numbers))
print("Maximum value:", max(numbers))
print("Minimum value:", min(numbers))
print("Sum of elements:", sum(numbers))
print("Sorted list:", sorted(numbers))

# -------- STRING OPERATIONS --------
text = "hello world"

print("\nString:", text)
print("Length of string:", len(text))
print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Title case:", text.title())
print("Count of 'l':", text.count('l'))
print("Replace 'world' with 'Python':", text.replace("world", "Python"))

# -------- DICTIONARY OPERATIONS --------
student = {
    "name": "Amit",
    "age": 22,
    "course": "BCA"
}

print("\nDictionary:", student)
print("Length of dictionary:", len(student))
print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())

# Accessing value using get()
print("Name:", student.get("name"))

# Using update()
student.update({"age": 23})
print("After update:", student)