import json


def load_data():
    try:
        with open("transaction.json", "r") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_data_helper(transactions):
    with open("transaction.json", "w") as file:
        json.dump(transactions, file, indent=4)


def calculate_totals(transactions):
    income = sum(item["amount"] for item in transactions if item["type"] == "income")
    expense = sum(item["amount"] for item in transactions if item["type"] == "expense")
    return income, expense


def add_income(transactions):
    try:
        amount = int(input("Enter the amount: "))
        if amount <= 0:
            print("Amount must be greater than 0")
            return transactions
        transactions.append({"type": "income", "amount": amount})
        save_data_helper(transactions)
        income, expense = calculate_totals(transactions)
        print("The amount is successfully added! Current balance:", income - expense)
        return transactions
    except ValueError:
        print("You have entered an invalid input !")
        return transactions


def add_expense(transactions):
    try:
        amount = int(input("Enter the amount of the expense: "))
        if amount <= 0:
            print("You have entered an invalid input !")
            return transactions
        transactions.append({"type": "expense", "amount": amount})
        save_data_helper(transactions)
        income, expense = calculate_totals(transactions)
        print("The expense has been added! Latest balance:", income - expense)
        return transactions
    except ValueError:
        print("You have entered an invalid input !")
        return transactions


def view_transaction(transactions):
    if not transactions:
        print("No transactions found!")
        return transactions
    for i, item in enumerate(transactions, start=1):
        print(f"{i}. {item['type'].title()}: {item['amount']}")
    return transactions


def Total_income(transactions):
    income, _ = calculate_totals(transactions)
    print("Total income:", income)
    return transactions


def total_expence(transactions):
    _, expense = calculate_totals(transactions)
    print("Total expense:", expense)
    return transactions


def current_balance(transactions):
    income, expense = calculate_totals(transactions)
    print("Current balance:", income - expense)
    return transactions


def category_summary(transactions):
    pass


def delete_transaction(transactions):
    pass


def main():
    transactions = load_data()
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
                transactions = add_income(transactions)
            case "2":
                transactions = add_expense(transactions)
            case "3":
                transactions = view_transaction(transactions)
            case "4":
                transactions = Total_income(transactions)
            case "5":
                transactions = total_expence(transactions)
            case "6":
                transactions = current_balance(transactions)
            case "7":
                transactions = category_summary(transactions)
            case "8":
                transactions = delete_transaction(transactions)
            case "9":
                break
            case _:
                print("Invalid input")


if __name__ == "__main__":
    main()
