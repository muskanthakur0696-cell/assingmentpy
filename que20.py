# Q20. Write a program to demonstrate file pointer operations using seek().

# Create and write to a file
with open("student2.txt", "w") as file:
    file.write("Hello Python\nWelcome to File Handling\nLearn seek function")

# Open file in read mode
with open("student2.txt", "r") as file:
    
    # Read first 5 characters
    print("Reading first 5 characters:")
    print(file.read(5))
    
    # Move pointer to beginning (position 0)
    file.seek(0)
    print("\nAfter seek(0), reading again:")
    print(file.read(5))
    
    # Move pointer to 6th position
    file.seek(6)
    print("\nAfter seek(6), reading next 10 characters:")
    print(file.read(10))
    
    # Move pointer to end of file
    file.seek(0, 2)
    print("\nFile pointer moved to end using seek(0,2).")
    print("Current position:", file.tell())