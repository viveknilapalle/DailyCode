# Day 7 — Week 1 Review and SQL Problem Set

**Primary SQL dialect:** PostgreSQL  
**Week 1 coverage:** Relational model, schema design, DDL, CRUD, filtering, NULL logic, expressions and functions.

---

## 1. Week 1 concept review

### 1.1 Database and relational model

A relational database stores data in tables made up of rows and columns.

- **Table:** Stores data about one entity, such as students or products.
- **Row:** One record in a table.
- **Column:** One attribute of a record.
- **Primary key (PK):** Uniquely identifies each row and cannot be NULL.
- **Foreign key (FK):** References a key in another table and helps enforce relationships.
- **UNIQUE:** Prevents duplicate values in a column or column combination.
- **NOT NULL:** Requires a value.
- **CHECK:** Enforces a condition on values.
- **DEFAULT:** Supplies a value when one is not provided.

Relationships can be one-to-one, one-to-many or many-to-many. A many-to-many relationship is normally implemented using a junction table containing foreign keys to the related tables.

**Grain** means what one row represents. For example, one row in `enrollments` can represent one student's enrolment in one course.

### 1.2 DDL — defining database structures

DDL (Data Definition Language) commands create or change database objects.

```sql
CREATE TABLE departments (
    department_id INTEGER PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL UNIQUE
);

ALTER TABLE departments ADD COLUMN location VARCHAR(100);
ALTER TABLE departments RENAME COLUMN location TO campus;
DROP TABLE departments;
```

| Command | Purpose |
|---|---|
| `CREATE` | Creates a database object |
| `ALTER` | Changes an existing object |
| `DROP` | Removes an object and its structure |
| `TRUNCATE` | Removes all rows but keeps the table structure |

`DELETE` removes selected rows or all rows while keeping the table. `TRUNCATE` removes all rows. `DROP` removes the table itself.

### 1.3 CRUD — working with records

CRUD means Create, Read, Update and Delete.

```sql
-- CREATE
INSERT INTO departments (department_id, department_name)
VALUES (1, 'Computer Science');

-- READ
SELECT department_id, department_name
FROM departments;

-- UPDATE
UPDATE departments
SET department_name = 'Computer Engineering'
WHERE department_id = 1;

-- DELETE
DELETE FROM departments
WHERE department_id = 1;
```

Always check the `WHERE` clause before running `UPDATE` or `DELETE`. Without it, every row can be affected.

PostgreSQL supports `RETURNING` to show affected rows:

```sql
UPDATE departments
SET department_name = 'Computer Engineering'
WHERE department_id = 1
RETURNING *;
```

### 1.4 Transactions and safe changes

A transaction groups changes so they can be committed together or rolled back.

```sql
BEGIN;

UPDATE products
SET price = price * 1.05
WHERE category = 'Electronics';

SELECT * FROM products WHERE category = 'Electronics';

COMMIT;
-- Use ROLLBACK instead of COMMIT if the changes should be cancelled.
```

- `BEGIN` starts a transaction.
- `COMMIT` saves the transaction.
- `ROLLBACK` cancels uncommitted changes.
- `SAVEPOINT` creates a point within a transaction to which you can roll back.

### 1.5 SELECT, filtering and sorting

```sql
SELECT column1, column2
FROM table_name
WHERE condition
ORDER BY column1 DESC
LIMIT 10 OFFSET 0;
```

| Syntax | Purpose | Example |
|---|---|---|
| `AS` | Column/table alias | `price AS product_price` |
| `DISTINCT` | Removes duplicate result rows | `SELECT DISTINCT category ...` |
| `=` / `<>` | Equal / not equal | `price <> 0` |
| `>` / `<` | Greater / less than | `price > 1000` |
| `>=` / `<=` | Greater/less than or equal | `stock <= 5` |
| `AND` | Both conditions must be true | `price > 500 AND stock > 0` |
| `OR` | At least one condition true | `category = 'Books' OR category = 'Games'` |
| `NOT` | Negates a condition | `NOT is_active` |
| `IN` | Matches any listed value | `category IN ('Books', 'Games')` |
| `BETWEEN` | Inclusive range | `price BETWEEN 100 AND 500` |
| `LIKE` | Pattern matching | `name LIKE 'A%'` |
| `ILIKE` | Case-insensitive pattern matching (PostgreSQL) | `name ILIKE '%phone%'` |
| `IS NULL` | Finds missing values | `rating IS NULL` |
| `IS NOT NULL` | Finds present values | `rating IS NOT NULL` |

Pattern symbols: `%` matches zero or more characters; `_` matches exactly one character.

Use parentheses when mixing `AND` and `OR`:

```sql
WHERE (category = 'Electronics' AND price > 1000)
   OR (category = 'Books' AND price < 500)
```

### 1.6 NULL logic

`NULL` means a value is missing or unknown. It is not the same as zero, an empty string or `FALSE`.

Do not compare NULL using `= NULL` or `<> NULL`.

```sql
WHERE rating IS NULL;
WHERE rating IS NOT NULL;
```

SQL conditions can evaluate to TRUE, FALSE or UNKNOWN. A row is returned by `WHERE` only when the condition is TRUE. For a NULL rating, `rating > 4` evaluates to UNKNOWN.

```sql
-- Include unrated products explicitly
SELECT *
FROM products
WHERE rating > 4 OR rating IS NULL;
```

`COALESCE` returns the first non-NULL expression:

```sql
SELECT COALESCE(rating, 0) AS display_rating
FROM products;
```

Use a fallback only when it makes sense. Replacing an unknown rating with zero for display does not mean the actual rating is zero.

`NULLIF(a, b)` returns NULL when the arguments are equal:

```sql
SELECT revenue / NULLIF(quantity, 0) AS unit_revenue
FROM sales;
```

PostgreSQL `IS DISTINCT FROM` compares values while treating NULL as a comparable value:

```sql
WHERE rating IS DISTINCT FROM 4.0;
```

### 1.7 Expressions and functions

An expression derives a value from columns, literals, operators and functions.

```sql
SELECT
    product_name,
    price,
    stock,
    ROUND(price * stock, 2) AS inventory_value,
    ROUND(price * (1 - discount_percent / 100.0), 2) AS sale_price
FROM products;
```

Arithmetic operators: `+`, `-`, `*`, `/`, `%`.

**String functions**

| Function | Purpose | Example |
|---|---|---|
| `CONCAT()` | Joins strings | `CONCAT(first_name, ' ', last_name)` |
| `TRIM()` | Removes outer spaces | `TRIM(product_name)` |
| `LOWER()` | Lowercase | `LOWER(email)` |
| `UPPER()` | Uppercase | `UPPER(product_code)` |
| `SUBSTRING()` | Extracts part of text | `SUBSTRING(code FROM 1 FOR 3)` |
| `REPLACE()` | Replaces text | `REPLACE(code, ' ', '-')` |

**Numeric functions**

```sql
SELECT
    ROUND(price, 2) AS rounded_price,
    ABS(price - 1000) AS difference_from_1000
FROM products;
```

**Type conversion**

```sql
SELECT CAST('125.50' AS NUMERIC(10, 2));
-- PostgreSQL shorthand
SELECT '125.50'::NUMERIC(10, 2);
```

A direct cast of invalid text, such as `'unknown'` to `INTEGER`, causes an error. Validate dirty input before casting.

PostgreSQL safe-conversion example:

```sql
SELECT CASE
    WHEN TRIM(raw_price) ~ '^[0-9]+([.][0-9]+)?$'
    THEN CAST(TRIM(raw_price) AS NUMERIC(10, 2))
    ELSE NULL
END AS price_clean
FROM raw_products;
```

This regular expression is limited to ordinary non-negative integer and decimal values.

---

## 2. Query debugging checklist

1. **Read the error:** Check the reported line/position and whether the error is syntax, missing object, type or constraint related.
2. **Check names and structure:** Confirm table/schema names, column spelling and data types.
3. **Build gradually:** Start with `SELECT * FROM products LIMIT 5;`, then add columns, filters, expressions and sorting one at a time.
4. **Check types and NULLs:** Inspect values before casting. Compare `COUNT(*)` with `COUNT(column)` to see how many non-NULL values exist.
5. **Check logic:** Add parentheses around mixed `AND`/`OR`; consider UNKNOWN from NULL; remember `BETWEEN` includes both endpoints.
6. **Test changes safely:** Preview an `UPDATE` or `DELETE` condition with `SELECT` first. Use a transaction when appropriate.

Useful inspection queries:

```sql
SELECT * FROM products LIMIT 5;

SELECT COUNT(*) AS total_rows,
       COUNT(rating) AS non_null_ratings
FROM products;
```

In the PostgreSQL `psql` terminal, `\d products` describes the table structure.

| Problem | Likely cause | What to check |
|---|---|---|
| `relation does not exist` | Table missing or wrong schema | Table name, schema, setup execution |
| `column does not exist` | Typo or incorrect column | Table definition and spelling |
| Syntax error | Missing comma, quote or parenthesis | Query near reported position |
| Invalid input syntax for type | Dirty text cast to numeric/date | Validate or clean source values |
| Duplicate key | PK/UNIQUE value already exists | Existing records and key values |
| Foreign key violation | Referenced parent row missing | Insert parent first or correct FK |
| Unexpected empty result | Filter too restrictive or NULL logic | Test each condition separately |
| Too many rows changed | Missing or incorrect `WHERE` | Preview with `SELECT` first |

---

## 3. Recreate the Week 1 schema from memory

Before checking the reference implementation, try to create a small college database with these tables:

1. `departments`: `department_id` primary key; `department_name` required and unique.
2. `students`: `student_id` primary key; `student_name` required; `email` unique; `department_id` foreign key to departments.
3. `courses`: `course_id` primary key; `course_name` required; `department_id` foreign key to departments.
4. `enrollments`: `enrollment_id` primary key; `student_id` and `course_id` foreign keys; `enrollment_date` required; unique combination of student and course.

### Reference implementation — check only after attempting it

```sql
CREATE TABLE departments (
    department_id INTEGER PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE students (
    student_id INTEGER PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE,
    department_id INTEGER REFERENCES departments(department_id)
);

CREATE TABLE courses (
    course_id INTEGER PRIMARY KEY,
    course_name VARCHAR(120) NOT NULL,
    department_id INTEGER REFERENCES departments(department_id)
);

CREATE TABLE enrollments (
    enrollment_id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL REFERENCES students(student_id),
    course_id INTEGER NOT NULL REFERENCES courses(course_id),
    enrollment_date DATE NOT NULL,
    UNIQUE (student_id, course_id)
);
```

The foreign keys from students and courses to departments represent one-to-many relationships. `enrollments` implements the many-to-many relationship between students and courses.

---

## 4. Week 1 mixed problem set — 15 questions

Use the college schema from Section 3 for Q1–Q3 and the `products` table from the earlier practice days for Q4–Q15. The products columns are: `product_id`, `product_name`, `category`, `brand`, `price`, `stock`, `rating`, `discount_percent`, `is_active`.

For each question, mark your attempt:

- **Independent (I):** Solved without notes, hints or solutions.
- **Hint-assisted (H):** Used a hint, but did not view the full solution.
- **Solution-assisted (S):** Viewed or followed the full solution.

Do not mark a question independent if you looked up its syntax while solving it.

### Schema and DDL

**Q1.** Recreate the four college tables (`departments`, `students`, `courses`, `enrollments`) with the required primary keys, foreign keys, NOT NULL and UNIQUE constraints.

**Q2.** Add a `phone_number` column to `students`. Then rename it to `phone`.

**Q3.** Insert at least two departments, three students and three courses. Add enrolment records for the students. Ensure referenced parent records exist before inserting enrolments.

### CRUD and transactions

**Q4.** Insert a new product with all required fields. Then retrieve the inserted row.

**Q5.** Increase the price of active Electronics products by 5%. Preview the affected rows first and use a transaction so you can inspect the result before committing.

**Q6.** Delete products that are inactive and have zero stock. First write a SELECT query to preview the rows that would be deleted.

### Filtering and sorting

**Q7.** Display product name, category, brand and price for products costing more than 1,000. Sort from highest to lowest price.

**Q8.** Find active products in the Electronics, Clothing or Accessories categories using `IN`.

**Q9.** Find products priced between 500 and 3,000 inclusive, with stock greater than 10. Sort by rating from highest to lowest.

**Q10.** Find products whose names contain the word `phone`, without case sensitivity in PostgreSQL.

### NULL logic and expressions

**Q11.** Find products with a missing rating. Then write another query to find products with a known rating.

**Q12.** Display every product's rating, replacing NULL with the text `Not rated`. Make sure the output type is compatible with the text fallback.

**Q13.** Display product name, price, discount percentage and calculated selling price. Round the selling price to two decimal places.

**Q14.** Display a standardised product code by trimming outer spaces and converting the brand to uppercase. If the brand is NULL, display `BRAND NOT PROVIDED`.

**Q15.** Find products that are either rated above 4.0 or have no rating, and have stock greater than 10. Use parentheses to make the intended logic clear.

---
