#Q.3 = Write a program to demonstrate variable assignment and swapping values.

# Variable Assignment
a = int(input("Enter value of a: "))
b = int(input("Enter value of b: "))

print("\nBefore swapping:")
print("a =", a)
print("b =", b)

# Swapping using a temporary variable
temp = a
a = b
b = temp

print("\nAfter swapping (using temporary variable):")
print("a =", a)
print("b =", b)

# Swapping without using a temporary variable
a, b = b, a

print("\nAfter swapping again (without temporary variable):")
print("a =", a)
print("b =", b)