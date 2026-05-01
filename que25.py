# Q25. Write a program demonstrating multiple exceptions handling.

try:
    # Taking input from user
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    # Division operation
    result = num1 / num2

    # Accessing list element
    numbers = [10, 20, 30]
    index = int(input("Enter index (0-2): "))
    print("List value:", numbers[index])

    print("Result of division:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

except ValueError:
    print("Error: Invalid input! Please enter numbers only.")

except IndexError:
    print("Error: List index out of range!")

except Exception as e:
    print("Unexpected error occurred:", e)

finally:
    print("Program execution completed.")