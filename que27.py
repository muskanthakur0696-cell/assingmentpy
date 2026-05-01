# Q27. Write a program using numpy to perform array operations(creation, indexing, arithmetic).

import numpy as np

# ---------------------------
# 1. ARRAY CREATION
# ---------------------------
print("=== ARRAY CREATION ===")

arr1 = np.array([10, 20, 30, 40, 50])
print("1D Array:", arr1)

arr2 = np.array([[1, 2, 3],
                 [4, 5, 6]])
print("2D Array:\n", arr2)


# ---------------------------
# 2. INDEXING AND SLICING
# ---------------------------
print("\n=== INDEXING & SLICING ===")

print("First element of arr1:", arr1[0])
print("Last element of arr1:", arr1[-1])

print("Slicing arr1 (index 1 to 3):", arr1[1:4])

print("Element arr2[1,2]:", arr2[1, 2])
print("First row of arr2:", arr2[0])


# ---------------------------
# 3. ARITHMETIC OPERATIONS
# ---------------------------
print("\n=== ARITHMETIC OPERATIONS ===")

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("Array a:", a)
print("Array b:", b)

print("Addition (a + b):", a + b)
print("Subtraction (a - b):", a - b)
print("Multiplication (a * b):", a * b)
print("Division (a / b):", a / b)


# ---------------------------
# 4. SCALAR OPERATIONS
# ---------------------------
print("\n=== SCALAR OPERATIONS ===")

print("arr1 + 10:", arr1 + 10)
print("arr1 * 2:", arr1 * 2)


# ---------------------------
# 5. MATRIX OPERATION (DOT PRODUCT)
# ---------------------------
print("\n=== MATRIX OPERATION ===")

result = np.dot(a, b)
print("Dot product of a and b:", result)