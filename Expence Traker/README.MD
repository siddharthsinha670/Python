# Python Expense Tracker

A beginner-friendly, command-line based Expense Tracker built using Python. This project helps users record income and expenses, manage transactions, and monitor their financial balance.

The project is designed to strengthen Python programming fundamentals through practical implementation.

---

## 1. Project Overview

**Project Name:** Python Expense Tracker  
**Language:** Python  
**Editor:** Antigravity  
**Storage:** JSON File  
**Project Level:** Beginner  
**Application Type:** CLI (Command Line Interface)

### Project Objective

To develop a Python application that allows users to manage their daily income and expenses, calculate their available balance, and maintain financial records using file handling.

---

## 2. Features

The application will include the following features:

| No. | Feature | Description |
|---|---|---|
| 1 | Add Income | Record money received |
| 2 | Add Expense | Record money spent |
| 3 | View Transactions | Display all income and expenses |
| 4 | Total Income | Calculate total income |
| 5 | Total Expenses | Calculate total expenses |
| 6 | Current Balance | Calculate remaining balance |
| 7 | Category Summary | Show expenses by category |
| 8 | Delete Transaction | Remove an existing transaction |
| 9 | Persistent Storage | Save records in a JSON file |
| 10 | Input Validation | Prevent invalid user input |
| 11 | Exception Handling | Handle unexpected errors |
| 12 | Exit Application | Close the application safely |

---

# 3. Requirements

Before starting, install:

1. Python 3
2. Visual Studio Code
3. Python Extension in VS Code

No external Python library is required for the initial version.

---

# 4. Project Folder Structure

Create the following structure in VS Code:

```text
expense_tracker/
│
├── main.py
├── transactions.json
└── README.md
```

### File Description

- `main.py` – Contains the main application and Python logic.
- `transactions.json` – Stores income and expense records.
- `README.md` – Contains project documentation and instructions.

---

# 5. Step-by-Step Development Guide

Follow these phases in order. Complete one phase before moving to the next.

## PHASE 1: Project Setup

**Tasks:**

1. Create a folder named `expense_tracker`.
2. Open the folder in VS Code.
3. Create `main.py`.
4. Create `transactions.json`.
5. Create `README.md`.
6. Run a basic Python program to verify your setup.

**Concepts Used:**
- Python installation
- VS Code
- Python file execution

**Completion:** Project environment is ready.

---

## PHASE 2: Create the Main Menu

Create a menu-driven application.

The menu should look like this:

```text
========== EXPENSE TRACKER ==========

1. Add Income
2. Add Expense
3. View Transactions
4. Total Income
5. Total Expenses
6. Current Balance
7. Category Summary
8. Delete Transaction
9. Exit

Enter your choice:
```

**Tasks:**

1. Display the menu.
2. Take input from the user.
3. Use conditional statements to identify the selected option.
4. Use a loop to display the menu repeatedly.
5. Exit when the user selects option 9.

**Concepts Used:**
- `print()`
- `input()`
- Variables
- Type conversion
- `if-elif-else`
- `while` loop

**Completion:** Menu-driven application works.

---

## PHASE 3: Add Income and Expenses

Now implement transaction recording.

### Income Example

```text
Enter income amount: 15000
Enter description: Monthly Pocket Money

Income added successfully!
```

### Expense Example

```text
Enter expense amount: 500
Enter category: Food
Enter description: Lunch

Expense added successfully!
```

**Tasks:**

1. Take transaction amount.
2. Take transaction category.
3. Take transaction description.
4. Identify whether the transaction is income or expense.
5. Store the transaction in a Python list or dictionary.

### Transaction Data Structure

Each transaction should contain:

```python
{
    "id": 1,
    "type": "expense",
    "amount": 500,
    "category": "Food",
    "description": "Lunch"
}
```

**Concepts Used:**
- Lists
- Dictionaries
- Functions
- `append()`
- Conditional statements

**Completion:** Users can add income and expenses.

---

## PHASE 4: View Transactions

Display all recorded transactions.

Example:

```text
========== TRANSACTIONS ==========

ID: 1
Type: Income
Amount: ₹15000
Description: Pocket Money

----------------------------------

ID: 2
Type: Expense
Amount: ₹500
Category: Food
Description: Lunch
```

**Tasks:**

1. Access the transaction list.
2. Use a loop to read each transaction.
3. Display transaction details.
4. Display a suitable message if no transactions exist.

**Concepts Used:**
- `for` loop
- Dictionary access
- List iteration
- Functions

**Completion:** All transactions can be displayed.

---

## PHASE 5: Calculate Income, Expenses and Balance

Implement financial calculations.

### Example

```text
Total Income: ₹15000
Total Expenses: ₹3500

Current Balance: ₹11500
```

**Tasks:**

1. Calculate total income.
2. Calculate total expenses.
3. Calculate the remaining balance.
4. Display all three values.

**Formula:**

```text
Balance = Total Income - Total Expenses
```

**Concepts Used:**
- Variables
- Loops
- Conditional statements
- Arithmetic operators
- Functions

**Completion:** Financial summary works correctly.

---

## PHASE 6: Implement JSON File Handling

Until now, transactions may exist only in memory.

If the application closes, those records will disappear.

Now implement permanent storage using JSON.

### Tasks

1. Import the `json` module.
2. Read existing transactions from `transactions.json`.
3. Load records when the application starts.
4. Save updated transactions whenever a record is added or deleted.
5. Handle cases where the JSON file is empty or does not exist.

### Example JSON Data

```json
[
    {
        "id": 1,
        "type": "income",
        "amount": 15000,
        "category": "Pocket Money",
        "description": "Monthly Pocket Money"
    },
    {
        "id": 2,
        "type": "expense",
        "amount": 500,
        "category": "Food",
        "description": "Lunch"
    }
]
```

**Concepts Used:**
- File Handling
- `open()`
- `read()`
- `write()`
- `json.load()`
- `json.dump()`
- `with` statement

**Completion:** Transactions remain saved even after closing the application.

---

## PHASE 7: Category-wise Expense Summary

Display how much money was spent in each category.

Example:

```text
========== CATEGORY SUMMARY ==========

Food       : ₹1500
Travel     : ₹1000
Shopping   : ₹700
Education  : ₹300

Total      : ₹3500
```

**Tasks:**

1. Read all expense transactions.
2. Identify their categories.
3. Group expenses by category.
4. Calculate the total for each category.
5. Display the summary.

**Concepts Used:**
- Dictionaries
- Loops
- Conditional statements
- Dictionary updating
- Functions

**Completion:** Category-wise expense report works.

---

## PHASE 8: Delete Transactions

Allow users to delete an existing transaction.

Example:

```text
Enter Transaction ID: 2

Transaction deleted successfully!
```

**Tasks:**

1. Display transaction IDs.
2. Take the ID from the user.
3. Find the matching transaction.
4. Remove the transaction.
5. Save the updated data in JSON.
6. Display a message if the ID does not exist.

**Concepts Used:**
- Lists
- Dictionaries
- Loops
- `remove()`
- Conditional statements

**Completion:** Users can delete transactions.

---

## PHASE 9: Input Validation and Exception Handling

Make the application reliable.

### Cases to Handle

| Situation | Expected Behaviour |
|---|---|
| User enters letters instead of amount | Display an error |
| User enters a negative amount | Reject the amount |
| User enters zero | Reject the amount |
| User selects an invalid menu option | Display an error |
| JSON file does not exist | Handle it safely |
| JSON file contains invalid data | Display or handle an error |
| User enters an invalid transaction ID | Display an error |

**Concepts Used:**
- `try`
- `except`
- `else`
- `finally`
- `ValueError`
- `FileNotFoundError`
- `JSONDecodeError`

**Completion:** Application handles common errors without crashing.

---

## PHASE 10: Final Testing

Test every feature before declaring the project complete.

| Test | Expected Result |
|---|---|
| Add income | Income is recorded |
| Add expense | Expense is recorded |
| View transactions | All records appear |
| Calculate income | Correct total appears |
| Calculate expenses | Correct total appears |
| Calculate balance | Correct balance appears |
| Category summary | Correct category totals appear |
| Delete transaction | Selected record is removed |
| Restart application | Old records remain available |
| Invalid amount | Error is handled |
| Invalid menu choice | Error is handled |

**Completion:** All features work correctly.

---

# 6. Suggested Function Structure

As the project grows, divide the code into functions.

Suggested function names:

```python
def display_menu():
    pass

def add_income():
    pass

def add_expense():
    pass

def view_transactions():
    pass

def calculate_total_income():
    pass

def calculate_total_expenses():
    pass

def calculate_balance():
    pass

def category_summary():
    pass

def delete_transaction():
    pass

def load_data():
    pass

def save_data():
    pass

def main():
    pass
```

These are suggested function names, not ready-made implementations. Write the logic yourself.

---

# 7. Python Concepts You Will Practise

| Python Concept | Project Usage |
|---|---|
| Variables | Store transaction values |
| Data Types | Amounts, IDs and descriptions |
| Input/Output | Take and display information |
| Operators | Calculate totals and balance |
| If-Else | Menu selection |
| Loops | Repeated menu and transaction display |
| Lists | Store transactions |
| Dictionaries | Store transaction details |
| Functions | Organize application logic |
| File Handling | Save and retrieve data |
| JSON | Persistent data storage |
| Exception Handling | Manage errors |
| Modules | Use Python's JSON module |

---

# 8. How to Run the Project

Open the project folder in VS Code.

Open the terminal:

```bash
python main.py
```

If your system uses the Python launcher:

```bash
py main.py
```

---

# 9. Future Improvements

After completing the basic version, upgrade the project.

### Version 2
- Add transaction date.
- Add monthly expense reports.
- Add search and filter options.
- Add transaction editing.
- Add sorting by amount or date.

### Version 3
- Use SQLite or MySQL instead of JSON.
- Implement Object-Oriented Programming.
- Create a graphical interface using Tkinter.

### Version 4
- Develop a web application using Django.
- Add user registration and login.
- Create an interactive dashboard.
- Add charts and expense analytics.

---

# 10. Project Completion Checklist

- [ ] Project folder created
- [ ] VS Code setup completed
- [ ] Main menu created
- [ ] Add income feature completed
- [ ] Add expense feature completed
- [ ] View transactions completed
- [ ] Total income completed
- [ ] Total expenses completed
- [ ] Balance calculation completed
- [ ] JSON storage completed
- [ ] Category summary completed
- [ ] Delete transaction completed
- [ ] Exception handling completed
- [ ] Input validation completed
- [ ] Testing completed
- [ ] README updated
- [ ] GitHub repository created

---

## 11. GitHub Upload

After completing and testing the project:

```bash
git init
git add .
git commit -m "Initial Expense Tracker Project"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with your actual GitHub repository URL.

---

## 12. Learning Strategy

Do not try to complete the entire project in one sitting.

Follow this sequence:

1. Understand the requirement.
2. Write the logic yourself.
3. Run the program.
4. Test with different inputs.
5. Fix errors.
6. Move to the next feature.

**Important:** Complete each phase before starting the next one. The objective is not just to finish an Expense Tracker; it is to understand how a real Python application is developed.