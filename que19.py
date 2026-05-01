# Q19. Write a program to copy contents of one file to another.

# Open source file in read mode
source = open("student2.txt", "r")

# Open destination file in write mode
destination = open("student.txt", "w")

# Read content from source file
content = source.read()

# Write content to destination file
destination.write(content)

# Close both files
source.close()
destination.close()

print("File copied successfully.")