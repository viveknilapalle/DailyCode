# Day 03: INSERT, UPDATE, DELETE and Safe Data Changes

## 1. Introduction

SQL provides commands to insert, modify and remove records from database tables.

These operations are part of **DML (Data Manipulation Language)**.

The main commands covered in this topic are:

| Command | Purpose |
|---|---|
| `INSERT` | Add new records |
| `UPDATE` | Modify existing records |
| `DELETE` | Remove selected records |
| `TRUNCATE` | Remove all records from a table |
| `RETURNING` | Display affected records (PostgreSQL) |

These commands change the data stored in tables. Therefore, they should be used carefully, especially when working with important databases.

---

## 2. INSERT – Adding Records

The `INSERT` command adds new records to a table.

### 2.1 Insert a Single Row

**Syntax:**

```sql
INSERT INTO table_name (column1, column2, column3)
VALUES (value1, value2, value3);
```

**Example:**

```sql
INSERT INTO departments (department_id, department_name)
VALUES (6, 'Artificial Intelligence');
```

This adds a new department to the `departments` table.

### 2.2 Insert Multiple Rows

You can insert multiple records using a single `INSERT` statement.

**Example:**

```sql
INSERT INTO departments (department_id, department_name)
VALUES
    (7, 'Data Science'),
    (8, 'Information Systems'),
    (9, 'Electrical Engineering');
```

This inserts three records into the table.

**Advantage:** Multiple-row insertion is generally more efficient and readable than executing separate INSERT statements for every record.

### 2.3 Insert Without Specifying All Columns

You can omit columns that have default values or allow NULL values.

For example:

```sql
INSERT INTO students (student_id, student_name, email)
VALUES (109, 'Ankit Verma', 'ankit@example.com');
```

Here, `department_id` is omitted. Since the column allows NULL, the database stores NULL for it.

**Important:** If a column has a NOT NULL constraint and no default value, you must provide a value.

### 2.4 INSERT INTO ... SELECT

The `INSERT INTO ... SELECT` statement copies records from one table or query result into another table.

**Syntax:**

```sql
INSERT INTO destination_table (column1, column2)
SELECT column1, column2
FROM source_table
WHERE condition;
```

**Example:**

Suppose we want to create a backup table containing students from the Computer Science department.

First, create the backup table:

```sql
CREATE TABLE cs_students_backup (
    student_id INT,
    student_name VARCHAR(100),
    email VARCHAR(150)
);
```

Then insert the selected records:

```sql
INSERT INTO cs_students_backup (
    student_id,
    student_name,
    email
)
SELECT
    student_id,
    student_name,
    email
FROM students
WHERE department_id = 1;
```

Only students belonging to department 1 are copied.

**Important:** The number and data types of the selected columns should be compatible with the destination columns.

---

## 3. UPDATE – Modifying Existing Records

The `UPDATE` command modifies existing records in a table.

### 3.1 Basic UPDATE

**Syntax:**

```sql
UPDATE table_name
SET column1 = value1
WHERE condition;
```

**Example:**

```sql
UPDATE students
SET email = 'amit.sharma@example.com'
WHERE student_id = 101;
```

This changes the email address of the student whose ID is 101.

### 3.2 Update Multiple Columns

You can modify multiple columns in the same statement.

```sql
UPDATE students
SET
    student_name = 'Amit Kumar Sharma',
    email = 'amit.kumar@example.com'
WHERE student_id = 101;
```

Both the student's name and email are updated.

### 3.3 UPDATE Without WHERE

Consider this statement:

```sql
UPDATE students
SET department_id = 1;
```

This updates every row in the `students` table.

It assigns department 1 to all students.

**Warning:** An UPDATE statement without a WHERE clause affects every row in the table.

Always verify your condition before executing an UPDATE.

### 3.4 UPDATE Using Existing Values

You can use the current value of a column to calculate its new value.

For example, suppose a table contains product prices:

```sql
CREATE TABLE products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100),
    price DECIMAL(10,2)
);
```

Increase every product price by 10%:

```sql
UPDATE products
SET price = price * 1.10;
```

This demonstrates that UPDATE can perform calculations using existing column values.

### 3.5 UPDATE with a Subquery

You can use another query to determine which records should be updated.

```sql
UPDATE students
SET department_id = 2
WHERE student_id IN (
    SELECT student_id
    FROM enrollments
    WHERE course_id = 203
);
```

This assigns department 2 to students enrolled in course 203.

This example is for learning subquery-based updates. In a real database, changing a student's department should follow the application's actual business rules.

---

## 4. DELETE – Removing Records

The `DELETE` command removes selected records from a table.

### 4.1 Delete a Single Record

**Syntax:**

```sql
DELETE FROM table_name
WHERE condition;
```

**Example:**

```sql
DELETE FROM students
WHERE student_id = 109;
```

This deletes the student whose ID is 109.

### 4.2 Delete Multiple Records

You can delete multiple records using a condition.

```sql
DELETE FROM students
WHERE department_id = 5;
```

This removes all students belonging to department 5.

### 4.3 DELETE Without WHERE

```sql
DELETE FROM students;
```

This deletes every record from the students table.

However, the table structure remains intact.

**Warning:** Always inspect the records selected by your WHERE condition before deleting them.

For example:

```sql
SELECT *
FROM students
WHERE department_id = 5;
```

If the returned records are exactly the ones you want to remove, you can proceed with DELETE.

---

## 5. TRUNCATE vs DELETE vs DROP

These three commands have different purposes.

| Feature | DELETE | TRUNCATE | DROP |
|---|---|---|---|
| Purpose | Remove selected or all rows | Remove all rows | Remove database object |
| WHERE condition | Supported | Not supported | Not supported |
| Table structure | Preserved | Preserved | Removed |
| Can remove all records | Yes | Yes | Removes table itself |
| DML / DDL | DML | DDL | DDL |
| Typical use | Delete specific records | Empty a table | Remove an unwanted table |

### 5.1 DELETE

```sql
DELETE FROM students
WHERE student_id = 105;
```

Removes only the selected student.

To remove all rows:

```sql
DELETE FROM students;
```

### 5.2 TRUNCATE

```sql
TRUNCATE TABLE students;
```

Removes all rows from the table without removing its structure.

PostgreSQL also supports:

```sql
TRUNCATE TABLE students RESTART IDENTITY;
```

This resets associated identity sequences.

### 5.3 DROP

```sql
DROP TABLE students;
```

Removes the entire students table, including its data and structure.

**Important:** DROP should be used only when you genuinely want to remove the database object.

### 5.4 Which One Should You Use?

- Use DELETE when you want to remove selected records.
- Use TRUNCATE when you want to empty a table.
- Use DROP when you want to remove the table itself.

PostgreSQL supports transactional rollback for these operations when executed inside an appropriate transaction. MySQL has important differences, particularly because TRUNCATE and many DDL statements cause implicit commits.

---

## 6. RETURNING – Inspecting Affected Records

PostgreSQL supports the `RETURNING` clause with INSERT, UPDATE and DELETE.

It allows you to immediately see the records affected by a statement.

### 6.1 INSERT with RETURNING

```sql
INSERT INTO students (
    student_id,
    student_name,
    email,
    department_id
)
VALUES (
    110,
    'Riya Sharma',
    'riya@example.com',
    1
)
RETURNING *;
```

Returns the inserted record.

### 6.2 UPDATE with RETURNING

```sql
UPDATE students
SET email = 'new.riya@example.com'
WHERE student_id = 110
RETURNING *;
```

Returns the updated record.

### 6.3 DELETE with RETURNING

```sql
DELETE FROM students
WHERE student_id = 110
RETURNING *;
```

Returns the deleted record.

**Why is RETURNING useful?**

- Confirms which record was inserted.
- Shows the updated values.
- Helps verify exactly which records were deleted.
- Reduces the need for a separate SELECT query.

**MySQL difference:** MySQL does not support PostgreSQL's general `RETURNING` clause for INSERT, UPDATE and DELETE. Use SELECT statements to inspect the affected records and check the affected-row count through your client or application.

---

## 7. Safe Data Changes

When modifying a database, accidental changes can cause data loss or incorrect information.

A safe approach is to inspect the affected records before executing UPDATE or DELETE.

### 7.1 Always Use WHERE Conditions

Unsafe:

```sql
UPDATE students
SET department_id = 2;
```

Safe:

```sql
UPDATE students
SET department_id = 2
WHERE student_id = 103;
```

Unsafe:

```sql
DELETE FROM students;
```

Safe:

```sql
DELETE FROM students
WHERE student_id = 103;
```

### 7.2 Preview Records Before Updating or Deleting

Before executing:

```sql
DELETE FROM students
WHERE department_id = 5;
```

First execute:

```sql
SELECT *
FROM students
WHERE department_id = 5;
```

Check the returned records before proceeding.

### 7.3 Use Transactions

A transaction allows multiple database operations to be treated as a single unit.

If something goes wrong before the transaction is committed, you can roll back the changes.

Important transaction commands:

| Command | Purpose |
|---|---|
| BEGIN | Starts a transaction |
| COMMIT | Permanently saves the transaction changes |
| ROLLBACK | Cancels uncommitted changes |
| SAVEPOINT | Creates a point to which you can roll back |

### 7.4 Transaction Example: Safe UPDATE

```sql
BEGIN;

UPDATE students
SET email = 'temporary@example.com'
WHERE student_id = 101
RETURNING *;

-- Inspect the returned result.

ROLLBACK;
```

The update is performed temporarily, but ROLLBACK cancels it.

If the result is correct and you want to save the change, use COMMIT instead:

```sql
BEGIN;

UPDATE students
SET email = 'amit.updated@example.com'
WHERE student_id = 101
RETURNING *;

COMMIT;
```

### 7.5 Transaction Example: Safe DELETE

```sql
BEGIN;

DELETE FROM students
WHERE student_id = 108
RETURNING *;

-- Verify that the correct record was selected.

ROLLBACK;
```

The deleted record is restored because the transaction was rolled back.

If you are satisfied with the deletion, replace ROLLBACK with COMMIT.

### 7.6 Using SAVEPOINT

A SAVEPOINT allows you to undo only part of a transaction.

```sql
BEGIN;

UPDATE students
SET email = 'updated@example.com'
WHERE student_id = 101;

SAVEPOINT first_change;

UPDATE students
SET department_id = 3
WHERE student_id = 102;

-- Undo the second update only.
ROLLBACK TO SAVEPOINT first_change;

COMMIT;
```

The first update is committed, while the second update is undone.

**Important:** A transaction can protect uncommitted changes, but it does not replace backups. Once a transaction is committed, a normal ROLLBACK cannot undo it.

---

## 8. Commands That Change Data vs Structure

SQL commands can be classified based on what they modify.

### Data Manipulation Language (DML)

DML commands modify records inside tables.

Examples:

```sql
INSERT INTO students ...
UPDATE students ...
DELETE FROM students ...
```

### Data Definition Language (DDL)

DDL commands modify database structures.

Examples:

```sql
CREATE TABLE ...
ALTER TABLE ...
DROP TABLE ...
TRUNCATE TABLE ...
```

### Transaction Control Language (TCL)

TCL commands manage transactions.

Examples:

```sql
BEGIN;
COMMIT;
ROLLBACK;
SAVEPOINT first_change;
```

### Summary

| Command | Category | What it changes |
|---|---|---|
| INSERT | DML | Adds records |
| UPDATE | DML | Modifies records |
| DELETE | DML | Removes records |
| TRUNCATE | DDL | Removes all records |
| DROP | DDL | Removes database objects |
| BEGIN | TCL | Starts a transaction |
| COMMIT | TCL | Saves changes |
| ROLLBACK | TCL | Cancels uncommitted changes |

---

## 9. Practical Example: Complete CRUD Operations

CRUD stands for:

- Create
- Read
- Update
- Delete

These are the four basic operations performed on database records.

Using the students table:

### Create

```sql
INSERT INTO students (
    student_id,
    student_name,
    email,
    department_id
)
VALUES (
    111,
    'Arjun Mehta',
    'arjun@example.com',
    1
);
```

### Read

```sql
SELECT *
FROM students
WHERE student_id = 111;
```

### Update

```sql
UPDATE students
SET email = 'arjun.mehta@example.com'
WHERE student_id = 111;
```

### Delete

```sql
DELETE FROM students
WHERE student_id = 111;
```

These operations form the foundation of database interaction in applications.

---

## 10. Important Points to Remember

1. INSERT adds new records to a table.
2. Multiple records can be inserted in a single INSERT statement.
3. INSERT INTO ... SELECT copies query results into another table.
4. UPDATE modifies existing records.
5. DELETE removes records but preserves the table structure.
6. TRUNCATE removes all records while retaining the table structure.
7. DROP removes the table itself.
8. RETURNING helps inspect affected records in PostgreSQL.
9. WHERE conditions are important for safe UPDATE and DELETE operations.
10. BEGIN, COMMIT and ROLLBACK help manage database transactions.
11. Always preview records before executing potentially destructive operations.
12. A successful transaction commit cannot normally be undone using ROLLBACK.

---

## 11. PostgreSQL vs MySQL: Quick Differences

| Feature | PostgreSQL | MySQL |
|---|---|---|
| INSERT multiple rows | Supported | Supported |
| INSERT INTO ... SELECT | Supported | Supported |
| UPDATE | Supported | Supported |
| DELETE | Supported | Supported |
| TRUNCATE | Supported | Supported |
| RETURNING for INSERT/UPDATE/DELETE | Supported | Not generally supported |
| Transactions | Supported | Supported with transactional engines such as InnoDB |
| TRUNCATE rollback | Supported inside transactions | Causes implicit commit |

For this learning roadmap, practise PostgreSQL syntax first and learn MySQL differences as you encounter them.

---

## 12. Common Mistakes

### Mistake 1: Forgetting WHERE

```sql
UPDATE students
SET department_id = 2;
```

**Problem:** Every student's department is changed.

**Correction:** Add an appropriate WHERE condition.

### Mistake 2: Deleting Records Before Checking

```sql
DELETE FROM students
WHERE department_id = 1;
```

**Problem:** You may delete more records than intended.

**Correction:** Run a SELECT query with the same condition first.

### Mistake 3: Confusing DELETE and DROP

- DELETE removes records.
- DROP removes the table.

### Mistake 4: Assuming ROLLBACK Works After COMMIT

Once committed, the transaction is saved. ROLLBACK cannot reverse it.

### Mistake 5: Forgetting Foreign Key Dependencies

A record referenced by another table may not be deletable.

For example, a student referenced in the enrollments table cannot normally be deleted while those enrollment records still exist.

You must handle the related records according to the database's intended relationship rules.

---

## 13. Day 3 Practice Problems

Use the existing college database and its four tables.

### A. INSERT Practice

1. Insert a new department named 'Cyber Security'.
2. Insert three new students in a single INSERT statement.
3. Insert a new course into the courses table.
4. Insert multiple enrollment records.
5. Create a backup table for students and copy all students belonging to department 1 using INSERT INTO ... SELECT.

### B. UPDATE Practice

6. Change the email address of student 102.
7. Update the names of two selected students.
8. Change the department of student 105.
9. Update multiple columns of a selected student.
10. Write an UPDATE statement that changes a value based on a condition.

### C. DELETE Practice

11. Delete the student you inserted in question 2.
12. Delete a selected enrollment record.
13. Delete all test records belonging to a particular department, after checking their IDs.
14. Demonstrate the difference between DELETE and TRUNCATE using a separate test table.

### D. RETURNING Practice (PostgreSQL)

15. Insert a student and display the inserted record using RETURNING.
16. Update a student's email and display the updated record.
17. Delete a test enrollment and display the deleted record.

### E. Transaction Practice

18. Start a transaction and update a student's email. Roll back the transaction and verify that the original email remains.
19. Start a transaction, delete a test enrollment, inspect the result and commit the transaction.
20. Perform two updates using a SAVEPOINT. Roll back only the second update.

### F. Conceptual Questions

21. What is the difference between DELETE, TRUNCATE and DROP?
22. What happens when UPDATE is executed without WHERE?
23. What is the purpose of RETURNING?
24. Why should you preview records before DELETE?
25. What is the difference between COMMIT and ROLLBACK?

---

