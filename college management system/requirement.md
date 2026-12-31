# College Management System
## Software Requirement Specification (SRS)

**Project Name:** College Management System  
**Project Type:** Desktop Application  
**Language:** Python  
**GUI Framework:** Tkinter  
**Database:** MySQL  
**Database Connector:** MySQL Connector  

---

# 1. Introduction

## 1.1 Purpose

The purpose of the College Management System is to develop a desktop-based application that helps colleges manage their academic and administrative activities digitally.

The system will maintain student records, teacher information, departments, courses, attendance, examinations, and results in a centralized MySQL database.

The application will use Python for business logic and Tkinter for the graphical user interface.

## 1.2 Project Scope

The system will provide the following facilities:

- Student Management
- Teacher Management
- Department Management
- Course Management
- Student Enrollment
- Attendance Management
- Examination Management
- Result Management
- Search and Reporting

The application will initially focus on administrative operations. Separate student and teacher dashboards may be added after the core modules are completed.

## 1.3 Objectives

- Reduce manual record management.
- Maintain accurate student and teacher information.
- Store academic records securely.
- Reduce data duplication.
- Provide quick access to college information.
- Generate attendance and examination reports.
- Demonstrate practical implementation of DBMS concepts.

---

# 2. User Roles

The system will support three types of users.

## 2.1 Administrator

The administrator will have access to all major management operations.

Responsibilities:

- Manage students.
- Manage teachers.
- Manage departments.
- Manage courses.
- Manage enrollments.
- View attendance records.
- Manage examinations.
- View student results.

## 2.2 Teacher

Teachers will have access to academic operations.

Responsibilities:

- View personal profile.
- View assigned courses.
- View enrolled students.
- Mark student attendance.
- Enter examination marks.
- View academic records.

## 2.3 Student

Students will have access to their academic information.

Responsibilities:

- View personal profile.
- View enrolled courses.
- Check attendance.
- View examination results.

---

# 3. Functional Requirements

Functional requirements describe what the application must do.

## FR-01: Authentication

- The system must provide a login interface.
- Users must log in using valid credentials.
- The system must identify the user's role.
- Users must be able to log out.
- Invalid login attempts must display an error message.

## FR-02: Student Management

The administrator must be able to:

- Add new student records.
- View all student records.
- Update student information.
- Search students using roll number or name.
- Deactivate student records.
- View individual student details.

Student information:

- Student ID
- Roll Number
- Full Name
- Email
- Phone Number
- Date of Birth
- Gender (optional)
- Address
- Department
- Admission Date
- Enrollment Status

## FR-03: Teacher Management

The administrator must be able to:

- Add teachers.
- View teacher records.
- Update teacher information.
- Search teachers.
- Deactivate teacher records.
- Assign teachers to courses.

Teacher information:

- Teacher ID
- Full Name
- Email
- Phone Number
- Department
- Designation
- Joining Date

## FR-04: Department Management

The administrator must be able to:

- Add departments.
- View departments.
- Update department details.
- Search departments.
- Deactivate departments when they are no longer in use.

Department information:

- Department ID
- Department Name
- Department Code
- Description

## FR-05: Course Management

The administrator must be able to:

- Add new courses.
- View available courses.
- Update course information.
- Search courses.
- Assign courses to departments.

Course information:

- Course ID
- Course Code
- Course Name
- Department ID
- Credits
- Semester

## FR-06: Student Enrollment

The system must:

- Enroll students in courses.
- Display enrolled courses.
- Maintain academic year information.
- Maintain semester information.
- Prevent duplicate enrollment.

## FR-07: Attendance Management

Teachers must be able to:

- View students enrolled in assigned courses.
- Mark attendance.
- Update attendance when authorized.
- View attendance history.
- Generate attendance summaries.

Attendance statuses:

- Present
- Absent
- Late

The system must prevent duplicate attendance records for the same student enrollment and date.

## FR-08: Examination Management

The system must allow authorized users to:

- Create examinations.
- Assign examinations to courses.
- Define examination dates.
- Set maximum marks.
- View examination details.

## FR-09: Result Management

Teachers must be able to:

- Enter student marks.
- Update marks when authorized.
- View examination results.
- Generate student result reports.

Validation:

- Marks cannot be negative.
- Marks cannot exceed maximum marks.
- Results must belong to valid examinations and student enrollments.

## FR-10: Search and Reporting

The system must provide:

- Student search.
- Teacher search.
- Course search.
- Department-wise student reports.
- Course-wise attendance reports.
- Examination result reports.

---

# 4. Non-Functional Requirements

Non-functional requirements describe how the application should perform.

## NFR-01: Performance

- The application should respond quickly to normal user operations.
- Database queries should be optimized.
- Frequently searched fields should use appropriate indexes.

## NFR-02: Security

- Passwords must not be stored in plain text.
- Database credentials must not be exposed in source code.
- Parameterized SQL queries must be used.
- Access must be restricted according to user roles.
- Unauthorized users must not access restricted modules.

## NFR-03: Reliability

- The application should handle database connection errors.
- Invalid input should not crash the application.
- Failed database transactions should be rolled back.
- Data integrity must be maintained using database constraints.

## NFR-04: Usability

- The application should have a simple interface.
- Navigation should be clear.
- Forms should have meaningful labels.
- Error and success messages should be understandable.

## NFR-05: Maintainability

- The project should use modular Python files.
- Database operations should be separated from GUI code.
- Functions and classes should have meaningful names.
- Code should be documented where necessary.

---

# 5. System Requirements

## 5.1 Hardware Requirements

- Processor: Intel Core i3 or equivalent.
- RAM: Minimum 4 GB.
- Storage: Minimum 500 MB free space.
- Display: Standard desktop display.

## 5.2 Software Requirements

- Operating System: Windows 10/11 or compatible OS.
- Python: Python 3.
- Database: MySQL Server.
- IDE: Visual Studio Code.
- GUI Framework: Tkinter.
- Connector: mysql-connector-python.

---

# 6. Database Requirements

The application will use a relational database named `college_db`.

The database will contain the following tables:

1. users
2. departments
3. students
4. teachers
5. courses
6. enrollments
7. teaching_assignments
8. attendance
9. exams
10. results

## Database Constraints

- Every table must have a primary key.
- Foreign keys must maintain relationships.
- Unique constraints must prevent duplicate records.
- NOT NULL constraints must protect required fields.
- CHECK constraints must validate appropriate values.
- Referential integrity must be maintained.

## Database Design Principles

- Follow First Normal Form (1NF).
- Follow Second Normal Form (2NF).
- Follow Third Normal Form (3NF).
- Avoid unnecessary data duplication.
- Use appropriate indexes for frequently searched columns.

---

# 7. System Architecture

The application will follow a modular architecture.

```text
             USER
               |
               v
          TKINTER GUI
               |
               v
        PYTHON APPLICATION
               |
               v
        BUSINESS LOGIC
               |
               v
        DATABASE LAYER
               |
               v
        MYSQL CONNECTOR
               |
               v
          MYSQL DB
```

### Component Responsibilities

**Tkinter:** Handles the graphical interface.

**Python:** Handles application logic and validation.

**MySQL Connector:** Establishes communication between Python and MySQL.

**MySQL:** Stores and manages application data.

---

# 8. Input Validation Requirements

The system must validate user inputs before storing them.

Examples:

- Student name cannot be empty.
- Roll number must be unique.
- Email must follow a valid format.
- Phone number must contain valid digits.
- Course must belong to an existing department.
- Attendance must use an accepted status.
- Examination marks must be within the allowed range.
- Required fields must not be empty.

---

# 9. Error Handling Requirements

The system must handle:

- Invalid login credentials.
- Duplicate student records.
- Duplicate teacher records.
- Missing required information.
- Invalid database connections.
- Database query errors.
- Foreign key constraint violations.
- Invalid examination marks.
- Unexpected application errors.

Errors should be displayed through meaningful messages instead of exposing technical tracebacks to normal users.

---

# 10. Testing Requirements

The following operations must be tested:

| Test Case | Expected Result |
|---|---|
| Add valid student | Student added successfully |
| Add duplicate roll number | Duplicate record rejected |
| Search existing student | Student details displayed |
| Update student | Information updated |
| Add valid teacher | Teacher added |
| Create course | Course created |
| Enroll student | Enrollment created |
| Mark attendance | Attendance saved |
| Enter valid marks | Result saved |
| Enter marks above maximum | Validation error |
| Invalid login | Access denied |
| Database disconnected | Connection error displayed |

---

# 11. Project Limitations

The initial version will have the following limitations:

- It will be a desktop-based application.
- It will require a working MySQL server.
- Online access will not be included.
- Online fee payment will not be included.
- SMS and email notifications will not be included.
- Advanced analytics will not be included.

These features may be considered for future versions.

---

# 12. Future Enhancements

Possible future improvements:

- Fee Management System.
- Library Management System.
- Timetable Management.
- PDF Report Generation.
- Excel Export.
- Email Notifications.
- Online Student Portal.
- Cloud Database Integration.
- Advanced Dashboard and Analytics.

---

# 13. Project Deliverables

The final project should contain:

- Complete Python source code.
- MySQL database schema.
- SQL sample data.
- ER Diagram.
- Relational Schema.
- Database Normalization Documentation.
- Functional Desktop Application.
- Testing Documentation.
- Screenshots.
- README.md.
- requirements.txt.

---

# 14. Acceptance Criteria

The project will be considered complete when:

- Users can log in according to their assigned roles.
- Admin can manage students, teachers, departments, and courses.
- Student enrollment works correctly.
- Teachers can manage attendance.
- Examination and result management work correctly.
- Data is stored and retrieved from MySQL.
- Validation and error handling work correctly.
- Database relationships and constraints are functioning.
- The application passes its main test cases.
- Project documentation is complete.

---

**Document Status:** Initial Requirement Specification  
**Project:** College Management System  
**Version:** 1.0