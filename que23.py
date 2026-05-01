import sqlite3

# 1. Database se connect karna (Ek dummy file banegi 'bank.db')
conn = sqlite3.connect('bank.db')
cursor = conn.cursor()

# Table banana (sirf pehli baar ke liye)
cursor.execute('CREATE TABLE IF NOT EXISTS Accounts (id TEXT, balance REAL)')
cursor.execute('INSERT INTO Accounts VALUES ("A", 1000), ("B", 1000)')

try:
    # Transaction shuru ho chuka hai (Python sqlite3 automatically karta hai)
    print("Transaction shuru ho raha hai...")

    # Step 1: Account A se 500 minus karna
    cursor.execute('UPDATE Accounts SET balance = balance - 500 WHERE id = "A"')

    # Step 2: Account B mein 500 plus karna
    cursor.execute('UPDATE Accounts SET balance = balance + 500 WHERE id = "B"')

    # Agar sab sahi raha, toh COMMIT karein
    conn.commit()
    print("COMMIT successful! Paise transfer ho gaye.")

except Exception as e:
    # Agar beech mein koi error aaya, toh ROLLBACK karein
    conn.rollback()
    print(f"Error aaya: {e}. ROLLBACK kar diya gaya hai.")

finally:
    # Check current balance
    cursor.execute('SELECT * FROM Accounts')
    print("Current Balances:", cursor.fetchall())
    conn.close()