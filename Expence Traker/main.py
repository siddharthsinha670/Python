def add_income(balance):
    try:
        amount = int(input("Enter the amount: "))
        if amount <= 0:
            print("Amount must be greater than 0")
            return balance
        balance += amount
        print("The amount is successfully added.......")
        return balance
    except ValueError:
        print("You have entered an invalid input !")
        return balance

def add_expense(balance):
    try:
        amount = int(input("Enter the amount of the expense: "))
        if amount < 0:
            print("You have entered the invalid input !")
        else:
            balance += amount
            print("The expenses has been added to your account.")
    except ValueError:
        print("You have entered an invalid input !")
                    
def view_transaction(balance):
    pass
def Total_income(balance):
    pass
def total_expence(balance):
    pass
def current_balance(balance):
    pass
def category_summary(balance):
    pass
def delete_transaction(balance):
    pass

def main(balance=0):
    try:
        accNumber = int(input("Enter the account number: "))
        print("The account number is:", accNumber)
    except ValueError:
        print("Invalid account number!")
        return

    while True:
        print("\nExpense Tracker | Choose an option")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Transactions")
        print("4. Total Income")
        print("5. Total Expenses")
        print("6. Current Balance")
        print("7. Category Summary")
        print("8. Delete Transaction")
        print("9. Exit")

        choice = input("Enter your choice: ")

        match choice:
            case "1":
                balance = add_income(balance)
            case "2":
                add_expense(balance)
            case "3":
                view_transaction(balance)
            case "4":
                Total_income(balance)
            case "5":
                total_expence(balance)
            case "6":
                current_balance(balance)
            case "7":
                category_summary(balance)
            case "8":
                delete_transaction(balance)
            case "9":
                break
            case _:
                print("Invalid input")

if __name__ == "__main__":
    main()
