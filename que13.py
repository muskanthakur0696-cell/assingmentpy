# Q13. Write a program to perform tuple operations and demonstrate immutability.

# Creating a tuple
my_tuple = (10, 20, 30, 40, 50)
print("Original Tuple:", my_tuple)

# Accessing elements
print("First element:", my_tuple[0])
print("Last element:", my_tuple[-1])

# Slicing
print("Sliced Tuple (1 to 3):", my_tuple[1:4])

# Concatenation
tuple2 = (60, 70)
new_tuple = my_tuple + tuple2
print("After Concatenation:", new_tuple)

# Repetition
print("Tuple Repetition:", my_tuple * 2)

# Membership test
print("Is 30 in tuple?", 30 in my_tuple)

# Length of tuple
print("Length of tuple:", len(my_tuple))

# Iteration
print("Iterating through tuple:")
for i in my_tuple:
    print(i, end=" ")
print()

# Demonstrating Immutability
try:
    my_tuple[0] = 100   # This will raise an error
except TypeError as e:
    print("Error (Immutability Demonstrated):", e)

# Workaround (convert to list, modify, convert back)
temp_list = list(my_tuple)
temp_list[0] = 100
modified_tuple = tuple(temp_list)
print("Modified Tuple (using list conversion):", modified_tuple)