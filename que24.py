# Q24. Write a program to handle exceptions using try-except blocks.

try:
    # Taking input from user
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    # Division operation
    result = num1 / num2

    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

except ValueError:
    print("Error: Please enter valid integer numbers!")

except Exception as e:
    print("Unexpected error occurred:", e)

finally:
    print("Program execution completed.")