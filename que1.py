#Q1. Write a program to demonstrate different numeric data types (int, float) and type conversion.

# Integer (int) example
a = 10
print("Value of a:", a)
print("Type of a:", type(a))

# Float example
b = 5.75
print("\nValue of b:", b)
print("Type of b:", type(b))

# Type Conversion: int to float
c = float(a)
print("\nAfter converting int to float:")
print("Value of c:", c)
print("Type of c:", type(c))

# Type Conversion: float to int
d = int(b)
print("\nAfter converting float to int:")
print("Value of d:", d)
print("Type of d:", type(d))

# Taking user input and converting type
num = input("\nEnter a number: ")

# Convert input (string) to int
num_int = int(num)
print("Converted to int:", num_int, "Type:", type(num_int))

# Convert input (string) to float
num_float = float(num)
print("Converted to float:", num_float, "Type:", type(num_float))