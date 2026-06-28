from db import add_transaction, create_table, get_transactions, delete_transaction, total_amount

create_table() 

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