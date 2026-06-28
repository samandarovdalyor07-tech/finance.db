import sqlite3  # Sqlite kutibxonasini import qilamiz


def delete_transaction(transaction_id):
    conn = get_connection()
    conn.execute("DELETE FROM transactions WHERE id = ?", (transaction_id,))
    conn.commit()
    conn.close()

def get_connection():
    # connection yaratamiz va finance.db faylini yaratamiz
    connection = sqlite3.connect("finance.db")
    return connection


def create_table():
    conn = get_connection()  # connectionni olamiz
    # SQL Query yordamida transactions jadvalini yaratamiz, agar mavjud bo'lmasa
    conn.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            description TEXT,
            category TEXT,
            date TEXT NOT NULL
        );
    """)
    conn.commit()  # o'zgarishlarni saqlaymiz
    conn.close()  # connectionni yopamiz


def get_transactions():
    conn = get_connection()
    cursor = conn.execute("SELECT * FROM transactions")
    rows = cursor.fetchall()   # actually pull the data into memory
    conn.close()
    return rows


def add_transaction(amount, description, category, date):
    conn = get_connection()
    conn.execute("INSERT INTO transactions (amount, description, category, date) VALUES (?, ?, ?, ?)",
                  (amount, description, category, date))
    conn.commit()
    conn.close()





create_table()
add_transaction(100.0, "Salary", "Income", "2024-06-01")
transactions = get_transactions()
print("Transactions after adding a new transaction", transactions)
delete_transaction(2)
def total_amount():
    conn = get_connection()
    cursor = conn.execute("SELECT SUM(amount) FROM transactions")
    total = cursor.fetchone()[0]
    conn.close()
    return total

while True:
    print("\n1. Add Transaction")
    print("2. List Transactions")
    print("3. Delete Transaction")
    print("4. Total Amount")
    print("0. Quit")
    choice = input("Choose: ").strip()

    if choice == "1":
        add_transaction(
            float(input("Enter amount: "))
            , input("Enter description: ")
            , input("Enter category: ")
            , input("Enter date (YYYY-MM-DD): ")
            
        )
    elif choice == "2":
        transactions = get_transactions()
        for transaction in transactions:
            print(transaction)
    elif choice == "3":
        transaction_id = int(input("Enter transaction ID to delete: "))
        delete_transaction(transaction_id)
    elif choice == "4":
        print("Total Amount: ", total_amount())
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")