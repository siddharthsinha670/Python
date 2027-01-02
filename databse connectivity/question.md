## Goal

Practice connecting Python applications to MySQL using `mysql-connector-python`. Complete the questions in order, run each program, and verify the result directly in MySQL.

## Prerequisites

- Python basics: variables, functions, loops, conditions, lists, dictionaries, and exception handling.
- MySQL Server installed and running.
- MySQL user credentials available.
- Install the connector:

```bash
python -m pip install mysql-connector-python
```

## Standard connection pattern

Use your own MySQL username and password. Do not hard-code real passwords in projects you share.

```python
import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password"
)

if connection.is_connected():
    print("Connected to MySQL successfully")

connection.close()
```

## Practice database

Create a database and use it for the exercises.

```sql
CREATE DATABASE python_db;
USE python_db;

CREATE TABLE students (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    age INT,
    course VARCHAR(50),
    marks DECIMAL(5,2)
);
```

## Level 1 — Connection fundamentals

- [ ]  **Q1.** Write a Python program to connect to the MySQL server and print a success message.
- [ ]  **Q2.** Modify the program to check whether the connection is active using `is_connected()`.
- [ ]  **Q3.** Connect directly to the `python_db` database.
- [ ]  **Q4.** Display the MySQL server version using a cursor and `SELECT VERSION()`.
- [ ]  **Q5.** Display the currently selected database using `SELECT DATABASE()`.
- [ ]  **Q6.** Write a program that closes the cursor and connection safely, even if an error occurs.

## Level 2 — INSERT and SELECT

- [ ]  **Q7.** Insert one student record into the `students` table using Python.
- [ ]  **Q8.** Take student name, age, course, and marks from the user and insert the record.
- [ ]  **Q9.** Insert at least five student records using `executemany()`.
- [ ]  **Q10.** Display all student records using `fetchall()`.
- [ ]  **Q11.** Display only one student record using `fetchone()`.
- [ ]  **Q12.** Search for a student using `student_id` and display the matching record.
- [ ]  **Q13.** Display students whose marks are greater than 75.
- [ ]  **Q14.** Display students belonging to a course entered by the user.

## Level 3 — UPDATE and DELETE

- [ ]  **Q15.** Update the marks of a student using their `student_id`.
- [ ]  **Q16.** Update a student's course and age using a parameterized query.
- [ ]  **Q17.** Delete a student record using `student_id`.
- [ ]  **Q18.** Ask for confirmation before deleting a student record.
- [ ]  **Q19.** Display the number of affected rows after an INSERT, UPDATE, or DELETE using `cursor.rowcount`.

## Level 4 — Python and MySQL integration

- [ ]  **Q20.** Create a menu-driven student management program with options: Add, View All, Search, Update, Delete, and Exit.
- [ ]  **Q21.** Create a function `add_student()` that accepts student details and inserts them into MySQL.
- [ ]  **Q22.** Create separate functions for viewing, searching, updating, and deleting student records.
- [ ]  **Q23.** Use `try-except-finally` to handle connection errors and ensure resources are closed.
- [ ]  **Q24.** Use parameterized queries with `%s` placeholders for every value supplied by the user. Do not build SQL by joining user input into the query string.
- [ ]  **Q25.** Use `commit()` after successful data changes and `rollback()` if a database operation fails.

## Level 5 — Challenge questions

- [ ]  **Q26.** Create a login program that checks a user's email and password against a MySQL table. Use parameterized queries; do not store plain-text passwords in a real application.
- [ ]  **Q27.** Create a table named `courses` and display each student with their course details using an appropriate JOIN.
- [ ]  **Q28.** Create a student result report showing total students, average marks, highest marks, and lowest marks.
- [ ]  **Q29.** Add input validation so age and marks cannot contain invalid values. Also enforce suitable ranges.
- [ ]  **Q30.** Build a command-line Student Management System using Python functions and MySQL. Data must remain saved after the program is closed and restarted.

## Important concepts to practise

| Concept | Purpose |
| --- | --- |
| `mysql.connector.connect()` | Establish a MySQL connection |
| `connection.cursor()` | Create a cursor to execute SQL |
| `cursor.execute()` | Execute an SQL statement |
| `cursor.executemany()` | Execute a statement for multiple records |
| `cursor.fetchone()` | Fetch one result row |
| `cursor.fetchall()` | Fetch all result rows |
| `connection.commit()` | Save pending database changes |
| `connection.rollback()` | Undo pending changes in a transaction |
| `cursor.rowcount` | Get the number of affected rows |
| `connection.is_connected()` | Check connection status |
| `cursor.close()` / `connection.close()` | Release database resources |

## Common errors to understand

- **Access denied:** Check the MySQL username, password, and user permissions.
- **Connection refused / WinError 10061:** Check whether the MySQL service is running and whether the host and port are correct.
- **Unknown database:** Confirm that `python_db` exists and the database name is spelled correctly.
- **Table doesn't exist:** Confirm that the table was created in the selected database.
- **Not all parameters were used in the SQL statement:** Check the number and placement of `%s` placeholders and the values passed to `execute()`.
- **Integrity error:** Check primary keys, unique constraints, and NOT NULL requirements.

## Completion checklist

- [ ]  I can connect Python to MySQL without errors.
- [ ]  I can create and select a database.
- [ ]  I can perform INSERT, SELECT, UPDATE, and DELETE from Python.
- [ ]  I understand cursors, placeholders, and parameterized queries.
- [ ]  I can use commit and rollback correctly.
- [ ]  I can handle connection and SQL errors.
- [ ]  I have completed the menu-driven Student Management System.

**Practice rule:** Write the code yourself first. Run it, inspect the database output, and debug errors before checking documentation.