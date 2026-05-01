# Q10. Write a program to perform string operations (slicing, concatenation, reversing).

# Input strings
str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

# 1. Slicing (example: first 3 characters)
slice_str = str1[:3]
print("Sliced string (first 3 characters of str1):", slice_str)

# 2. Concatenation (joining two strings)
concat_str = str1 + str2
print("Concatenated string:", concat_str)

# 3. Reversing the string
reverse_str = str1[::-1]
print("Reversed string (str1):", reverse_str)