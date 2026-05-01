# Q26. Write a program using finally and custom exceptions.

# Custom Exception class
class AgeTooSmallError(Exception):
    pass

try:
    # Taking input from user
    age = int(input("Enter your age: "))

    # Checking condition
    if age < 18:
        raise AgeTooSmallError("Age must be 18 or above!")

    print("You are eligible.")

except AgeTooSmallError as e:
    print("Custom Exception:", e)

except ValueError:
    print("Error: Please enter a valid number!")

finally:
    print("Program execution completed (finally block executed).")