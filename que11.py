#Q11. Write a program to count frequency of characters in a string.

# Input string
text = input("Enter a string: ")

# Dictionary to store frequency
freq = {}

# Count characters
for char in text:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1

# Display result
print("Character frequencies:")
for char, count in freq.items():
    print(f"'{char}' : {count}")