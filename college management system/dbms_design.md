# Database Design Document
## College Management System

**Project Name:** College Management System  
**Database:** MySQL 8.0  
**Backend:** Python  
**Database Connector:** mysql-connector-python  
**Version:** 1.0

---

# 1. Introduction

This document describes the database design of the College Management System. It defines the database tables, attributes, data types, primary keys, foreign keys, constraints, and relationships.

The database will store and manage:

- User accounts and authentication
- Student information
- Teacher information
- Department information
- Course information
- Student enrollments
- Teaching assignments
- Attendance records
- Examination details
- Student results

# 2. Database Objectives

1. Store college information in a structured format.
2. Maintain relationships between students, teachers, departments, and courses.
3. Avoid unnecessary data duplication.
4. Maintain data integrity using primary and foreign keys.
5. Support CRUD operations.
6. Generate attendance and examination reports.
7. Provide secure role-based access.

# 3. Database Tables

The database consists of the following 10 tables:

| No. | Table Name | Purpose |
|---|---|---|
| 1 | users | Login and authentication |
| 2 | departments | Department information |
| 3 | students | Student information |
| 4 | teachers | Teacher information |
| 5 | courses | Course information |
| 6 | enrollments | Student course enrollment |
| 7 | teaching_assignments | Teacher course assignments |
| 8 | attendance | Attendance records |
| 9 | exams | Examination information |
| 10 | results | Student examination results |

# 4. Table Structure

## 4.1 Users Table

**Purpose:** Stores login credentials and roles for administrators, teachers, and students.

| Column | Data Type | Constraint |
|---|---|---|
| user_id | INT | PRIMARY KEY, AUTO_INCREMENT |
| username | VARCHAR(50) | UNIQUE, NOT NULL |
| email | VARCHAR(100) | UNIQUE, NOT NULL |
| password_hash | VARCHAR(255) | NOT NULL |
| role | ENUM | NOT NULL |
| status | ENUM | DEFAULT 'active' |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP |

**Allowed roles:** `admin`, `teacher`, `student`

**Allowed status:** `active`, `inactive`

Note: Passwords must be stored as secure password hashes, never as plain text.

## 4.2 Departments Table

**Purpose:** Stores information about different college departments.

| Column | Data Type | Constraint |
|---|---|---|
| department_id | INT | PRIMARY KEY, AUTO_INCREMENT |
| department_code | VARCHAR(20) | UNIQUE, NOT NULL |
| department_name | VARCHAR(100) | UNIQUE, NOT NULL |
| description | TEXT | NULL |
| status | ENUM('active', 'inactive') | NOT NULL, DEFAULT 'active' |

Examples:
- Computer Science
- Commerce
- Management
- Mathematics

## 4.3 Students Table

**Purpose:** Stores personal and academic information about students.

| Column | Data Type | Constraint |
|---|---|---|
| student_id | INT | PRIMARY KEY, AUTO_INCREMENT |
| user_id | INT | NULL, UNIQUE, FOREIGN KEY -> users(user_id) |
| roll_no | VARCHAR(30) | UNIQUE, NOT NULL |
| name | VARCHAR(100) | NOT NULL |
| email | VARCHAR(100) | UNIQUE, NOT NULL |
| phone | VARCHAR(15) | NULL |
| date_of_birth | DATE | NULL |
| gender | VARCHAR(20) | NULL |
| address | TEXT | NULL |
| department_id | INT | NOT NULL, FOREIGN KEY -> departments(department_id) |
| admission_date | DATE | NOT NULL |
| status | ENUM('active', 'inactive', 'graduated') | NOT NULL, DEFAULT 'active' |

**Status:** `active`, `inactive`, `graduated`

Note: `user_id` is nullable so administrators can register student records before or independently of creating a login account.

## 4.4 Teachers Table

**Purpose:** Stores teacher information and department details.

| Column | Data Type | Constraint |
|---|---|---|
| teacher_id | INT | PRIMARY KEY, AUTO_INCREMENT |
| user_id | INT | NULL, UNIQUE, FOREIGN KEY -> users(user_id) |
| name | VARCHAR(100) | NOT NULL |
| email | VARCHAR(100) | UNIQUE, NOT NULL |
| phone | VARCHAR(15) | NULL |
| department_id | INT | NOT NULL, FOREIGN KEY -> departments(department_id) |
| designation | VARCHAR(100) | NULL |
| joining_date | DATE | NULL |
| status | ENUM('active', 'inactive') | NOT NULL, DEFAULT 'active' |

Note: `user_id` is nullable so administrators can add faculty records before or independently of creating a login account.

## 4.5 Courses Table

**Purpose:** Stores information about courses offered by different departments.

| Column | Data Type | Constraint |
|---|---|---|
| course_id | INT | PRIMARY KEY, AUTO_INCREMENT |
| course_code | VARCHAR(20) | UNIQUE, NOT NULL |
| course_name | VARCHAR(100) | NOT NULL |
| department_id | INT | NOT NULL, FOREIGN KEY -> departments(department_id) |
| credits | INT | NOT NULL, CHECK (credits BETWEEN 1 AND 10) |
| semester | INT | NOT NULL, CHECK (semester BETWEEN 1 AND 12) |
| description | TEXT | NULL |

## 4.6 Enrollments Table

**Purpose:** Connects students with their selected courses.

A student can enroll in multiple courses, and a course can have multiple students.

| Column | Data Type | Constraint |
|---|---|---|
| enrollment_id | INT | PRIMARY KEY, AUTO_INCREMENT |
| student_id | INT | NOT NULL, FOREIGN KEY -> students(student_id) |
| course_id | INT | NOT NULL, FOREIGN KEY -> courses(course_id) |
| academic_year | VARCHAR(9) | NOT NULL |
| semester | INT | NOT NULL, CHECK (semester BETWEEN 1 AND 12) |
| enrollment_date | DATE | NOT NULL |

**Unique constraint:** `UNIQUE (student_id, course_id, academic_year, semester)`

A student cannot enroll in the same course twice in the same academic year and semester.

## 4.7 Teaching Assignments Table

**Purpose:** Connects teachers with the courses they teach.

| Column | Data Type | Constraint |
|---|---|---|
| assignment_id | INT | PRIMARY KEY, AUTO_INCREMENT |
| teacher_id | INT | NOT NULL, FOREIGN KEY -> teachers(teacher_id) |
| course_id | INT | NOT NULL, FOREIGN KEY -> courses(course_id) |
| academic_year | VARCHAR(9) | NOT NULL |
| semester | INT | NOT NULL, CHECK (semester BETWEEN 1 AND 12) |

**Unique constraint:** `UNIQUE (teacher_id, course_id, academic_year, semester)`

Prevents assigning the same teacher to the same course twice in the same academic year and semester.

## 4.8 Attendance Table

**Purpose:** Maintains daily attendance records for enrolled students.

| Column | Data Type | Constraint |
|---|---|---|
| attendance_id | INT | PRIMARY KEY, AUTO_INCREMENT |
| enrollment_id | INT | NOT NULL, FOREIGN KEY -> enrollments(enrollment_id) |
| attendance_date | DATE | NOT NULL |
| attendance_status | ENUM('Present', 'Absent', 'Late') | NOT NULL |
| marked_by | INT | NULL, FOREIGN KEY -> users(user_id) |

**Allowed attendance status:**
- Present
- Absent
- Late

**Unique constraint:** `UNIQUE (enrollment_id, attendance_date)` — one enrollment can have multiple attendance records, but only one record per date.

## 4.9 Exams Table

**Purpose:** Stores examination details for different courses.

| Column | Data Type | Constraint |
|---|---|---|
| exam_id | INT | PRIMARY KEY, AUTO_INCREMENT |
| course_id | INT | NOT NULL, FOREIGN KEY -> courses(course_id) |
| exam_name | VARCHAR(100) | NOT NULL |
| exam_date | DATE | NOT NULL |
| max_marks | DECIMAL(6,2) | NOT NULL, CHECK (max_marks > 0) |
| academic_year | VARCHAR(9) | NOT NULL |
| semester | INT | NOT NULL, CHECK (semester BETWEEN 1 AND 12) |

**Unique constraint:** `UNIQUE (course_id, exam_name, academic_year, semester)`

## 4.10 Results Table

**Purpose:** Stores marks obtained by students in examinations.

| Column | Data Type | Constraint |
|---|---|---|
| result_id | INT | PRIMARY KEY, AUTO_INCREMENT |
| exam_id | INT | NOT NULL, FOREIGN KEY -> exams(exam_id) |
| enrollment_id | INT | NOT NULL, FOREIGN KEY -> enrollments(enrollment_id) |
| marks_obtained | DECIMAL(6,2) | NOT NULL, CHECK (marks_obtained >= 0) |
| remarks | VARCHAR(255) | NULL |

**Unique constraint:** `UNIQUE (exam_id, enrollment_id)` — a student has at most one result entry per examination.

**Marks validation:** `marks_obtained >= 0` via `CHECK` constraint, and `marks_obtained <= exams.max_marks` enforced via MySQL triggers (`BEFORE INSERT` / `BEFORE UPDATE`) and Python validation.

# 5. Entity Relationships

The database contains the following relationships:

| Relationship | Type |
|---|---|
| Department → Students | One-to-Many |
| Department → Teachers | One-to-Many |
| Department → Courses | One-to-Many |
| Student → User | One-to-One |
| Teacher → User | One-to-One |
| Student → Courses | Many-to-Many |
| Teacher → Courses | Many-to-Many |
| Enrollment → Attendance | One-to-Many |
| Course → Exams | One-to-Many |
| Exam → Results | One-to-Many |

### Relationship Explanation

1. One department can contain multiple students.
2. One department can have multiple teachers.
3. One department can offer multiple courses.
4. Each student has one associated user account.
5. Each teacher has one associated user account.
6. A student can enroll in multiple courses.
7. A teacher can teach multiple courses.
8. Each enrollment can have multiple attendance records.
9. Each course can have multiple examinations.
10. Each examination can have multiple student results.

# 6. ER Diagram Structure

The major database relationships can be represented as:

```text
                 USERS
                /     \
               /       \
          STUDENTS     TEACHERS
              |           |
              |           |
         ENROLLMENTS   TEACHING_ASSIGNMENTS
              |           |
              |           |
           COURSES <------+
              |
              |
            EXAMS
              |
              |
            RESULTS

DEPARTMENTS
    |
    |---- STUDENTS
    |
    |---- TEACHERS
    |
    |---- COURSES

ENROLLMENTS
    |
    |---- ATTENDANCE
```

**Note:** This is a simplified relationship overview. The actual ER diagram should show all foreign-key connections.

# 7. Database Normalization

Normalization helps reduce data redundancy and maintain data consistency.

## First Normal Form (1NF)

A table is in 1NF when:

- Each column contains atomic values.
- There are no repeating groups.
- Each record can be uniquely identified.

Example:

Do not store multiple phone numbers or courses in one column.

## Second Normal Form (2NF)

A table is in 2NF when:

- It satisfies 1NF.
- Every non-key attribute depends on the whole candidate key.
- Partial dependencies are eliminated.

Example:

Student details should be stored in the students table rather than repeatedly stored in enrollment records.

## Third Normal Form (3NF)

A table is in 3NF when:

- It satisfies 2NF.
- There are no transitive dependencies between non-key attributes.

Example:

Department information should be stored in the departments table. Students should reference the department through `department_id`.

**Target:** The database should follow 3NF wherever practical.

# 8. SQL Database Creation

Create the database:

```sql
CREATE DATABASE IF NOT EXISTS college_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE college_db;
```

## 8.1 Create Users Table

```sql
CREATE TABLE users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('admin', 'teacher', 'student') NOT NULL,
    status ENUM('active', 'inactive') NOT NULL DEFAULT 'active',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

## 8.2 Create Departments Table

```sql
CREATE TABLE departments (
    department_id INT PRIMARY KEY AUTO_INCREMENT,
    department_code VARCHAR(20) NOT NULL UNIQUE,
    department_name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT NULL,
    status ENUM('active', 'inactive') NOT NULL DEFAULT 'active'
);
```

## 8.3 Create Students Table

```sql
CREATE TABLE students (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NULL UNIQUE,
    roll_no VARCHAR(30) NOT NULL UNIQUE,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    phone VARCHAR(15) NULL,
    date_of_birth DATE NULL,
    gender VARCHAR(20) NULL,
    address TEXT NULL,
    department_id INT NOT NULL,
    admission_date DATE NOT NULL,
    status ENUM('active', 'inactive', 'graduated') NOT NULL DEFAULT 'active',
    CONSTRAINT fk_students_user
        FOREIGN KEY (user_id) REFERENCES users(user_id)
        ON DELETE SET NULL ON UPDATE CASCADE,
    CONSTRAINT fk_students_department
        FOREIGN KEY (department_id) REFERENCES departments(department_id)
        ON DELETE RESTRICT ON UPDATE CASCADE
);
```

## 8.4 Create Teachers Table

```sql
CREATE TABLE teachers (
    teacher_id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NULL UNIQUE,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    phone VARCHAR(15) NULL,
    department_id INT NOT NULL,
    designation VARCHAR(100) NULL,
    joining_date DATE NULL,
    status ENUM('active', 'inactive') NOT NULL DEFAULT 'active',
    CONSTRAINT fk_teachers_user
        FOREIGN KEY (user_id) REFERENCES users(user_id)
        ON DELETE SET NULL ON UPDATE CASCADE,
    CONSTRAINT fk_teachers_department
        FOREIGN KEY (department_id) REFERENCES departments(department_id)
        ON DELETE RESTRICT ON UPDATE CASCADE
);
```

## 8.5 Create Courses Table

```sql
CREATE TABLE courses (
    course_id INT PRIMARY KEY AUTO_INCREMENT,
    course_code VARCHAR(20) NOT NULL UNIQUE,
    course_name VARCHAR(100) NOT NULL,
    department_id INT NOT NULL,
    credits INT NOT NULL CHECK (credits BETWEEN 1 AND 10),
    semester INT NOT NULL CHECK (semester BETWEEN 1 AND 12),
    description TEXT NULL,
    CONSTRAINT fk_courses_department
        FOREIGN KEY (department_id) REFERENCES departments(department_id)
        ON DELETE RESTRICT ON UPDATE CASCADE
);
```

## 8.6 Create Enrollments Table

```sql
CREATE TABLE enrollments (
    enrollment_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    academic_year VARCHAR(9) NOT NULL,
    semester INT NOT NULL CHECK (semester BETWEEN 1 AND 12),
    enrollment_date DATE NOT NULL,
    CONSTRAINT uq_enrollment_term
        UNIQUE (student_id, course_id, academic_year, semester),
    CONSTRAINT fk_enrollments_student
        FOREIGN KEY (student_id) REFERENCES students(student_id)
        ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT fk_enrollments_course
        FOREIGN KEY (course_id) REFERENCES courses(course_id)
        ON DELETE RESTRICT ON UPDATE CASCADE
);
```

## 8.7 Create Teaching Assignments Table

```sql
CREATE TABLE teaching_assignments (
    assignment_id INT PRIMARY KEY AUTO_INCREMENT,
    teacher_id INT NOT NULL,
    course_id INT NOT NULL,
    academic_year VARCHAR(9) NOT NULL,
    semester INT NOT NULL CHECK (semester BETWEEN 1 AND 12),
    CONSTRAINT uq_teaching_assignment_term
        UNIQUE (teacher_id, course_id, academic_year, semester),
    CONSTRAINT fk_assignments_teacher
        FOREIGN KEY (teacher_id) REFERENCES teachers(teacher_id)
        ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT fk_assignments_course
        FOREIGN KEY (course_id) REFERENCES courses(course_id)
        ON DELETE RESTRICT ON UPDATE CASCADE
);
```

## 8.8 Create Attendance Table

```sql
CREATE TABLE attendance (
    attendance_id INT PRIMARY KEY AUTO_INCREMENT,
    enrollment_id INT NOT NULL,
    attendance_date DATE NOT NULL,
    attendance_status ENUM('Present', 'Absent', 'Late') NOT NULL,
    marked_by INT NULL,
    CONSTRAINT uq_attendance_daily
        UNIQUE (enrollment_id, attendance_date),
    CONSTRAINT fk_attendance_enrollment
        FOREIGN KEY (enrollment_id) REFERENCES enrollments(enrollment_id)
        ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT fk_attendance_marked_by
        FOREIGN KEY (marked_by) REFERENCES users(user_id)
        ON DELETE SET NULL ON UPDATE CASCADE
);
```

## 8.9 Create Exams Table

```sql
CREATE TABLE exams (
    exam_id INT PRIMARY KEY AUTO_INCREMENT,
    course_id INT NOT NULL,
    exam_name VARCHAR(100) NOT NULL,
    exam_date DATE NOT NULL,
    max_marks DECIMAL(6,2) NOT NULL CHECK (max_marks > 0),
    academic_year VARCHAR(9) NOT NULL,
    semester INT NOT NULL CHECK (semester BETWEEN 1 AND 12),
    CONSTRAINT uq_exam_course_term
        UNIQUE (course_id, exam_name, academic_year, semester),
    CONSTRAINT fk_exams_course
        FOREIGN KEY (course_id) REFERENCES courses(course_id)
        ON DELETE RESTRICT ON UPDATE CASCADE
);
```

## 8.10 Create Results Table

```sql
CREATE TABLE results (
    result_id INT PRIMARY KEY AUTO_INCREMENT,
    exam_id INT NOT NULL,
    enrollment_id INT NOT NULL,
    marks_obtained DECIMAL(6,2) NOT NULL CHECK (marks_obtained >= 0),
    remarks VARCHAR(255) NULL,
    CONSTRAINT uq_result_exam_enrollment
        UNIQUE (exam_id, enrollment_id),
    CONSTRAINT fk_results_exam
        FOREIGN KEY (exam_id) REFERENCES exams(exam_id)
        ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT fk_results_enrollment
        FOREIGN KEY (enrollment_id) REFERENCES enrollments(enrollment_id)
        ON DELETE RESTRICT ON UPDATE CASCADE
);
```

---

# 9. Candidate Keys, Functional Dependencies & Indexes

## 9.1 Candidate Keys Summary

| Table | Primary Key | Other Candidate Keys |
|---|---|---|
| `users` | `user_id` | `username`, `email` |
| `departments` | `department_id` | `department_code`, `department_name` |
| `students` | `student_id` | `roll_no`, `email`, `user_id` (when present) |
| `teachers` | `teacher_id` | `email`, `user_id` (when present) |
| `courses` | `course_id` | `course_code` |
| `enrollments` | `enrollment_id` | `(student_id, course_id, academic_year, semester)` |
| `teaching_assignments` | `assignment_id` | `(teacher_id, course_id, academic_year, semester)` |
| `attendance` | `attendance_id` | `(enrollment_id, attendance_date)` |
| `exams` | `exam_id` | `(course_id, exam_name, academic_year, semester)` |
| `results` | `result_id` | `(exam_id, enrollment_id)` |

## 9.2 Functional Dependencies (3NF Verification)
- **`departments`**: `department_id -> department_code, department_name, description, status`
- **`students`**: `student_id -> user_id, roll_no, name, email, phone, date_of_birth, gender, address, department_id, admission_date, status` (department attributes are not stored in `students`, preventing transitive dependencies)
- **`teachers`**: `teacher_id -> user_id, name, email, phone, department_id, designation, joining_date, status`
- **`courses`**: `course_id -> course_code, course_name, department_id, credits, semester, description`
- **`enrollments`**: `(student_id, course_id, academic_year, semester) -> enrollment_id, enrollment_date`
- **`attendance`**: `(enrollment_id, attendance_date) -> attendance_id, attendance_status, marked_by`
- **`exams`**: `(course_id, exam_name, academic_year, semester) -> exam_id, exam_date, max_marks`
- **`results`**: `(exam_id, enrollment_id) -> result_id, marks_obtained, remarks` (`max_marks` lives in `exams`, not `results`)

## 9.3 Indexes Plan

| Index Name | Table(Columns) | Purpose |
|---|---|---|
| `idx_students_name` | `students(name)` | Fast student search by name |
| `idx_students_dept_status` | `students(department_id, status)` | Department-wise active student reports |
| `idx_teachers_dept_status` | `teachers(department_id, status)` | Department-wise faculty lookup |
| `idx_courses_dept_sem` | `courses(department_id, semester)` | Course listing by department & semester |
| `idx_attendance_date` | `attendance(attendance_date)` | Date-wise attendance queries |
| `idx_exams_course_term` | `exams(course_id, academic_year, semester)` | Term-wise exam lookup |
