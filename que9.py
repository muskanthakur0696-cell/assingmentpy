# Q9. Demonstrate use of break, continue, and pass in loops.

# Demonstrate break, continue, and pass

for i in range(1, 6):
    # Skip iteration when i is 3
    if i == 3:
        continue
    # Stop loop when i is 5
    if i == 5:
        break

    print("Value of i:", i)

# Demonstrate pass statement
for i in range(1, 4):
    if i == 2:
        pass  # Placeholder, does nothing
    print("Pass example:", i)