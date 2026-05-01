# Q16. Write functions to organize a program that performs basic operations on strings and lists.

# -------- STRING FUNCTIONS --------
def string_operations(text):
    print("Original String:", text)
    print("Length:", len(text))
    print("Uppercase:", text.upper())
    print("Lowercase:", text.lower())
    print("Reversed:", text[::-1])
    print("Word Count:", len(text.split()))
    print("Replace 'Python' with 'Programming':", text.replace("Python", "Programming"))


# -------- LIST FUNCTIONS --------
def list_operations(lst):
    print("\nOriginal List:", lst)
    print("Length:", len(lst))
    print("Maximum:", max(lst))
    print("Minimum:", min(lst))
    print("Sum:", sum(lst))
    
    lst.append(100)
    print("After Append:", lst)
    
    lst.remove(lst[0])
    print("After Removing First Element:", lst)
    
    print("Sorted List:", sorted(lst))


# -------- MAIN PROGRAM --------
def main():
    # String input
    text = "Python is easy to learn"
    string_operations(text)
    
    # List input
    numbers = [10, 20, 5, 15]
    list_operations(numbers)


# Calling main function
main()# -------- STRING FUNCTIONS --------
def string_operations(text):
    print("Original String:", text)
    print("Length:", len(text))
    print("Uppercase:", text.upper())
    print("Lowercase:", text.lower())
    print("Reversed:", text[::-1])
    print("Word Count:", len(text.split()))
    print("Replace 'Python' with 'Programming':", text.replace("Python", "Programming"))


# -------- LIST FUNCTIONS --------
def list_operations(lst):
    print("\nOriginal List:", lst)
    print("Length:", len(lst))
    print("Maximum:", max(lst))
    print("Minimum:", min(lst))
    print("Sum:", sum(lst))
    
    lst.append(100)
    print("After Append:", lst)
    
    lst.remove(lst[0])
    print("After Removing First Element:", lst)
    
    print("Sorted List:", sorted(lst))


# -------- MAIN PROGRAM --------
def main():
    # String input
    text = "Python is easy to learn"
    string_operations(text)
    
    # List input
    numbers = [10, 20, 5, 15]
    list_operations(numbers)


# Calling main function
main()