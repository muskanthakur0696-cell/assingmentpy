# Q14. Write a program to perform dictionary operations (add, update, delete).

# Creating a dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "BCA"
}

print("Original Dictionary:", student)

# Adding a new key-value pair
student["grade"] = "A"
print("After Adding (grade):", student)

# Updating an existing value
student["age"] = 21
print("After Updating (age):", student)

# Updating using update() method
student.update({"course": "B.Tech"})
print("After Updating (course):", student)

# Deleting an element using pop()
student.pop("grade")
print("After Deleting (grade):", student)

# Deleting last inserted item using popitem()
student.popitem()
print("After popitem():", student)

# Deleting a specific key using del
del student["age"]
print("After Deleting (age):", student)

# Clearing the dictionary
student.clear()
print("After Clearing Dictionary:", student)