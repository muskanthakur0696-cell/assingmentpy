#Q12. Write a program to demonstrate list slicing and list manipulation.

# Create a list
my_list = [10, 20, 30, 40, 50, 60]

print("Original list:", my_list)

# -------- List Slicing --------
print("\nList Slicing:")
# 

# First 3 elements
print("First 3 elements:", my_list[:3])

# Last 3 elements
print("Last 3 elements:", my_list[-3:])

# Middle elements
print("Middle elements (index 1 to 4):", my_list[1:5])

# Reverse list using slicing
print("Reversed list:", my_list[::-1])


# -------- List Manipulation --------
print("\nList Manipulation:")

# Append element
my_list.append(70)
print("After append(70):", my_list)

# Insert element at index 2
my_list.insert(2, 25)
print("After insert(25 at index 2):", my_list)

# Remove element
my_list.remove(40)
print("After remove(40):", my_list)

# Pop element (last element)
my_list.pop()
print("After pop():", my_list)

# Update element
my_list[0] = 5
print("After updating index 0 to 5:", my_list)

# Sort list
my_list.sort()
print("After sorting:", my_list)