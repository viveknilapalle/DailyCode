# Day 01 – Database and Relational Model

## 1. Data vs Information

**Data** is a collection of raw facts that may not have meaning on its own.

Example:
- 101
- Vivek
- 85
- Computer Science

**Information** is processed and organised data that provides meaning.

Example: Vivek, a Computer Science student, scored 85 marks.

## 2. What is a Database?

A database is an organised collection of data that can be stored, accessed, managed and updated.

Examples:
- College student records
- Bank transactions
- Online shopping orders
- Hospital patient records

## 3. DBMS and RDBMS

### DBMS – Database Management System

Software used to create, store, retrieve, update and manage data.

Examples: Microsoft Access, MongoDB.

### RDBMS – Relational Database Management System

A type of database management system that stores data in related tables.

Examples:
- PostgreSQL
- MySQL
- Oracle Database
- Microsoft SQL Server

**Key difference:** An RDBMS organises data into tables and supports relationships between them. Relational databases commonly use SQL to work with data.

## 4. Relational Database Structure

A relational database organises data into tables.

| Term | Meaning |
|---|---|
| Table | Collection of related records |
| Row | One individual record |
| Column | One attribute of the records |
| Schema | Logical structure containing database objects |
| Entity | Real-world object or concept represented in a database |
| Attribute | Property of an entity |

Example: A Students table.

| student_id | student_name | department |
|---|---|---|
| 101 | Vivek | Computer Science |
| 102 | Rahul | Mechanical |
| 103 | Priya | Computer Science |

Here:
- Students is the entity/table.
- `student_id`, `student_name` and `department` are attributes/columns.
- Each student entry is a row/record.

## 5. Keys in a Relational Database

Keys help identify records and establish relationships between tables.

### Primary Key (PK)

A column or combination of columns that uniquely identifies each row in a table.

Properties:
- Must contain unique values.
- Cannot contain NULL values.
- Each table can have only one primary key constraint, though it may contain multiple columns.

Example: `student_id` in the Students table.

### Foreign Key (FK)

A column or combination of columns that references a candidate key, usually the primary key, in another table.

Purpose:
- Connects related tables.
- Helps maintain referential integrity.
- Prevents references to non-existent parent records.

Example: `department_id` in Students references `department_id` in Departments.

### Candidate Key

A minimal column or combination of columns that can uniquely identify a record.

A table can have multiple candidate keys. One is selected as the primary key.

Example: In a Students table, both `student_id` and `email` could be candidate keys if both are unique and non-null.

### Composite Key

A key consisting of two or more columns.

Example: In an Enrollment table, the combination of `student_id` and `course_id` can uniquely identify a student's enrollment in a course.

### Alternate Key

A candidate key that was not selected as the primary key.

Example: If `student_id` is the primary key and `email` is another candidate key, email is an alternate key.

## 6. Relationships Between Tables

Relationships describe how records in different tables are associated.

### One-to-One (1:1)

One record in a table is associated with at most one record in another table, and vice versa.

Example: A person and their passport, assuming each person has one passport and each passport belongs to one person.

### One-to-Many (1:N)

One record in a table can be associated with multiple records in another table.

Example: One department can have many students.

### Many-to-Many (M:N)

Multiple records in one table can be associated with multiple records in another table.

Example: A student can enrol in many courses, and each course can have many students.

A many-to-many relationship is implemented using an intermediate or junction table, such as Enrollments.

## 7. Referential Integrity

Referential integrity ensures that relationships between tables remain valid.

For example:
- A student cannot reference a department that does not exist.
- An enrollment cannot reference a non-existent student.
- An enrollment cannot reference a non-existent course.

Foreign key constraints help enforce referential integrity.

## 8. Grain of a Table

The **grain** describes exactly what one row in a table represents.

Examples:
- Students: One row represents one student.
- Courses: One row represents one course.
- Enrollments: One row represents one student's enrollment in one course.

Defining grain is important because it prevents incorrect data modelling, duplicate counting and inaccurate aggregations.

## 9. PostgreSQL Database Vocabulary

| Term | Meaning |
|---|---|
| Database | Container for database objects |
| Schema | Namespace that organises database objects |
| Table | Stores records in rows and columns |
| Constraint | Rule applied to data |
| Primary Key | Uniquely identifies a row |
| Foreign Key | References a key in another table |
| Query | Request to retrieve or manipulate data |

## 10. Quick Revision

- A database stores organised data.
- An RDBMS stores data in related tables.
- Tables contain rows and columns.
- Entities represent objects or concepts.
- Attributes describe entities.
- Primary keys identify records uniquely.
- Foreign keys establish relationships.
- Candidate keys are minimal unique identifiers.
- Composite keys contain multiple columns.
- One-to-many relationships are common in relational databases.
- Many-to-many relationships use junction tables.
- Referential integrity keeps table relationships valid.
- Grain defines what one row represents.
