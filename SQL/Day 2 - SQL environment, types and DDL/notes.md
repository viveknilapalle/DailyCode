# Day 02: SQL Environment, Data Types and DDL

## 1. SQL and relational database fundamentals

SQL (Structured Query Language) is used to define, query, modify and control data in relational database systems. A relational database stores data in tables. A table contains rows (records) and columns (attributes).

- **Database:** a logical collection of related data and database objects.
- **Schema:** a namespace inside a database that groups objects such as tables, views and functions. In PostgreSQL, `public` is the commonly used default schema.
- **Table:** a structured collection of rows and columns.
- **Primary key (PK):** column or set of columns that uniquely identifies each row. It must be unique and cannot be `NULL`.
- **Foreign key (FK):** column or set of columns whose values reference a candidate/primary key in another table (or the same table). It protects referential integrity.

A database design should represent each real-world entity once and connect related entities through keys. For this exercise:
- One customer can place many orders.
- One order can contain many order items.
- One product can appear in many order items.
- `order_items` connects `orders` and `products`.

## 2. SQL command families

| Family | Meaning | Purpose | Common commands |
|---|---|---|---|
| DDL | Data Definition Language | Define or change database structures | `CREATE`, `ALTER`, `DROP`, `TRUNCATE` |
| DML | Data Manipulation Language | Insert, change or delete table data | `INSERT`, `UPDATE`, `DELETE` |
| DQL | Data Query Language | Retrieve data | `SELECT` |
| DCL | Data Control Language | Manage permissions | `GRANT`, `REVOKE` |
| TCL | Transaction Control Language | Manage transactions | `BEGIN`, `COMMIT`, `ROLLBACK`, `SAVEPOINT` |

Some learning resources classify `SELECT` under DML; many courses and references teach it separately as DQL. The important point is understanding each command's purpose.

## 3. Database and schema setup

### PostgreSQL

```sql
-- Run database creation while connected to a different database,
-- such as the default postgres database.
CREATE DATABASE shop_db;

-- Connect to shop_db using your SQL client, then:
CREATE SCHEMA shop;

-- Use schema-qualified names:
CREATE TABLE shop.customers (
    customer_id INTEGER
);
```

PostgreSQL does not use `USE database_name` inside a normal SQL session. Connect to the database through `psql` (`\\connect shop_db`) or your database client.

### MySQL

```sql
CREATE DATABASE shop_db;
USE shop_db;

-- MySQL commonly treats schema as a synonym for database.
CREATE SCHEMA shop_db;
```

PostgreSQL supports multiple schemas inside one database. In MySQL, `CREATE SCHEMA` is a synonym for `CREATE DATABASE`.

## 4. DDL: CREATE, ALTER and DROP

### CREATE

Creates a database object.

```sql
CREATE TABLE example (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);
```

### ALTER

Changes an existing object's structure.

```sql
-- Add a column
ALTER TABLE example
ADD COLUMN email VARCHAR(255);

-- Change a default (PostgreSQL)
ALTER TABLE example
ALTER COLUMN name SET DEFAULT 'Unknown';

-- Remove a default (PostgreSQL)
ALTER TABLE example
ALTER COLUMN name DROP DEFAULT;

-- Rename a column (PostgreSQL and modern MySQL)
ALTER TABLE example
RENAME COLUMN name TO full_name;
```

To change a column's data type, PostgreSQL uses `ALTER COLUMN ... TYPE`; MySQL commonly uses `MODIFY COLUMN` and requires the full desired column definition.

```sql
-- PostgreSQL
ALTER TABLE example
ALTER COLUMN id TYPE BIGINT;

-- MySQL
ALTER TABLE example
MODIFY COLUMN id BIGINT;
```

### DROP

Removes a database object and its definition.

```sql
DROP TABLE example;
DROP TABLE IF EXISTS example;
```

`DROP` is different from `DELETE`: `DROP TABLE` removes the table structure, while `DELETE FROM table_name` removes selected/all rows but leaves the table.

Be careful with dependencies. A referenced parent table usually cannot be dropped while a foreign key depends on it unless the dependency is removed or a cascading operation is explicitly requested. Avoid using `CASCADE` casually.

## 5. Choosing data types

Choose a type that represents the data accurately, supports the required range and avoids unnecessary storage.

### Integer types

| PostgreSQL | MySQL | Typical use |
|---|---|---|
| `SMALLINT` | `SMALLINT` | Small whole numbers |
| `INTEGER` / `INT` | `INT` / `INTEGER` | IDs and ordinary counts |
| `BIGINT` | `BIGINT` | Very large whole numbers |

Do not use floating-point types for values that require exact decimal arithmetic, such as currency.

### Numeric precision

`NUMERIC(p, s)` / `DECIMAL(p, s)` stores exact decimal values.

- `p` = total number of digits (precision).
- `s` = number of digits after the decimal point (scale).
- `NUMERIC(10, 2)` allows up to 10 total digits, with 2 after the decimal point; for example, `12345678.90`.

PostgreSQL and MySQL both support `NUMERIC`/`DECIMAL`. For prices and monetary amounts, `NUMERIC(10,2)` or an appropriately sized `DECIMAL` is generally safer than `FLOAT` or `DOUBLE`.

### Text types

| PostgreSQL | MySQL | Notes |
|---|---|---|
| `CHAR(n)` | `CHAR(n)` | Fixed-length text |
| `VARCHAR(n)` | `VARCHAR(n)` | Variable-length text with a limit |
| `TEXT` | `TEXT` | Longer text |

Use `VARCHAR(n)` for values with a meaningful maximum length, such as an email address or product name. Use `TEXT` for descriptions whose length is less predictable. PostgreSQL does not provide a meaningful performance advantage for `VARCHAR(n)` over `TEXT` in ordinary use; the length limit is mainly a validation rule.

### Boolean

```sql
is_active BOOLEAN NOT NULL DEFAULT TRUE
```

PostgreSQL has a native `BOOLEAN` type (`TRUE`, `FALSE`, or `NULL`). MySQL accepts `BOOL`/`BOOLEAN` as aliases for `TINYINT(1)`; `0` is false and nonzero values are true.

### Date and time

| Type | Meaning |
|---|---|
| `DATE` | Calendar date |
| `TIME` | Time of day |
| `TIMESTAMP` | Date and time |
| `TIMESTAMP WITH TIME ZONE` | PostgreSQL timestamp with time-zone-aware input/output semantics |

PostgreSQL:
```sql
created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
```

MySQL:
```sql
created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
```

PostgreSQL's `TIMESTAMP WITH TIME ZONE` is commonly written `TIMESTAMPTZ`. It stores an instant normalized internally and displays it using the session time zone; it does not preserve the original time-zone name. MySQL `TIMESTAMP` converts between the session time zone and UTC; MySQL `DATETIME` does not perform that conversion. Choose deliberately and keep application/database time-zone handling consistent.

### Identity / auto-generated IDs

PostgreSQL standard identity syntax:
```sql
id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY
```

`GENERATED BY DEFAULT AS IDENTITY` permits explicit values when needed; `GENERATED ALWAYS` normally requires an override clause for explicit values.

MySQL:
```sql
id BIGINT AUTO_INCREMENT PRIMARY KEY
```

PostgreSQL also supports the older `SERIAL` family, but identity columns are the SQL-standard-style choice for new designs.

## 6. NULL, DEFAULT and constraints

### NULL

`NULL` represents a missing, unknown or not-applicable value. It is not the same as zero, an empty string or `FALSE`.

Incorrect:
```sql
WHERE email = NULL
```

Correct:
```sql
WHERE email IS NULL;
WHERE email IS NOT NULL;
```

Use `IS NULL` / `IS NOT NULL` to test for null values. Comparisons such as `= NULL` evaluate to unknown, not true.

### DEFAULT

A default is applied when an insert omits a column (or explicitly uses the `DEFAULT` keyword).

```sql
status VARCHAR(20) NOT NULL DEFAULT 'pending'
```

A default does not automatically replace an explicitly supplied `NULL`. If the column is nullable and the insert supplies `NULL`, the stored value is `NULL`.

### Constraints

| Constraint | Purpose |
|---|---|
| `NOT NULL` | Requires a value |
| `UNIQUE` | Prevents duplicate values (or duplicate combinations for a multi-column constraint) |
| `CHECK` | Requires a Boolean condition to be satisfied |
| `DEFAULT` | Supplies a value when omitted |
| `PRIMARY KEY` | Uniquely identifies rows; implies `NOT NULL` |
| `FOREIGN KEY` | Requires referenced values to exist in the parent table, subject to nullability |

Example:
```sql
CREATE TABLE products (
    product_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    sku VARCHAR(40) NOT NULL UNIQUE,
    price NUMERIC(10, 2) NOT NULL CHECK (price >= 0),
    is_active BOOLEAN NOT NULL DEFAULT TRUE
);
```

A `CHECK` condition that evaluates to `UNKNOWN` because of `NULL` generally does not reject the row. Combine `CHECK` with `NOT NULL` when a value is mandatory.

A `UNIQUE` constraint and `NULL`: PostgreSQL and MySQL normally allow multiple `NULL` values in a unique column because `NULL` is not treated as equal to another `NULL`. Use `NOT NULL UNIQUE` when every row must have a distinct, present value.

## 7. Primary keys and foreign keys

A primary key identifies a row in its own table. A foreign key references a key in another table.

For the shop model:
- `customers.customer_id` is the parent key for `orders.customer_id`.
- `orders.order_id` is the parent key for `order_items.order_id`.
- `products.product_id` is the parent key for `order_items.product_id`.

The `order_items` table uses a composite primary key `(order_id, product_id)`, so a product can appear at most once per order in this simple model. A more advanced design could use a separate `order_item_id` if repeated product lines are required.

<LearningViz type_id="SQL_PRIMARY_FOREIGN_KEY_CONSTRAINTS" />

## 8. Complete implementation: online shop schema

The companion `schema.sql` file contains the runnable PostgreSQL DDL for:
1. `customers`
2. `products`
3. `orders`
4. `order_items`

Design choices:
- IDs use `BIGINT GENERATED ALWAYS AS IDENTITY`.
- Currency uses `NUMERIC(10,2)` for exact decimal storage.
- Required fields use `NOT NULL`.
- Customer email and product SKU use `UNIQUE`.
- Prices and quantities use `CHECK` constraints.
- Status and timestamps use `DEFAULT`.
- Foreign keys connect orders to customers and order items to orders/products.
- `order_items` stores the unit price at the time of purchase, so later product price changes do not rewrite historical order values.

Run the script in a PostgreSQL database after connecting to it. The script creates a `shop` schema and uses schema-qualified table names.

## 9. MySQL equivalents at a glance

| Purpose | PostgreSQL | MySQL |
|---|---|---|
| Auto ID | `BIGINT GENERATED ALWAYS AS IDENTITY` | `BIGINT AUTO_INCREMENT` |
| Boolean | `BOOLEAN` | `BOOLEAN` / `BOOL` alias for `TINYINT(1)` |
| Exact decimal | `NUMERIC(10,2)` | `DECIMAL(10,2)` |
| Current timestamp default | `DEFAULT CURRENT_TIMESTAMP` | `DEFAULT CURRENT_TIMESTAMP` |
| Change type | `ALTER COLUMN col TYPE BIGINT` | `MODIFY COLUMN col BIGINT` |
| Set default | `ALTER COLUMN col SET DEFAULT ...` | `ALTER COLUMN col SET DEFAULT ...` (supported in current MySQL) |
| Database selection | Connect to database; `\\connect` in psql | `USE database_name` |
| Schema | Namespace within a database | `SCHEMA` is a synonym for database |

The exact syntax available can vary by server version. Check the version used in your environment before relying on newer DDL features.

## 10. Common mistakes

1. Using `= NULL` instead of `IS NULL`.
2. Using `FLOAT`/`DOUBLE` for currency where exact decimal values are needed.
3. Forgetting `NOT NULL` on required columns.
4. Creating a foreign key whose referenced and referencing types are incompatible.
5. Trying to insert an order with a customer ID that does not exist.
6. Dropping a parent table while child tables still reference it.
7. Assuming `DEFAULT` replaces an explicitly supplied `NULL`.
8. Forgetting that `PRIMARY KEY` already implies both uniqueness and non-nullability.
9. Choosing `VARCHAR` limits without considering realistic data lengths.
10. Confusing `DELETE` (rows) with `DROP` (table object).

## 11. Practical application

Before creating a table, identify:
- What one row represents.
- Which attributes are required and which may be unknown.
- Which attribute uniquely identifies a row.
- Which values must be unique.
- Which numeric ranges and decimal precision are needed.
- Which table relationships must be enforced.
- Which values should be supplied automatically.

For money, select a fixed precision and scale. For timestamps, decide how the application handles time zones. For relationships, create parent tables before child tables.

## 12. Independent practice

Use `practice.sql` for the unsolved exercises. Try them in your own PostgreSQL database. Do not look for a solution first: write the DDL, run it, inspect errors, and correct your design.

## 13. Interview questions

1. What is the difference between DDL, DML, DQL, DCL and TCL?
2. What is the difference between a database and a schema in PostgreSQL?
3. How do `DELETE`, `DROP` and `TRUNCATE` differ?
4. What do precision and scale mean in `NUMERIC(10,2)`?
5. Why is `NUMERIC` usually preferred over `FLOAT` for currency?
6. What is the difference between `CHAR`, `VARCHAR` and `TEXT`?
7. How does PostgreSQL `BOOLEAN` differ from MySQL `BOOLEAN`?
8. What is the difference between `TIMESTAMP` and `TIMESTAMPTZ` in PostgreSQL?
9. What is an identity column? How does MySQL implement auto-incrementing IDs?
10. Why does `column = NULL` not work?
11. What is the difference between `NOT NULL` and `UNIQUE`?
12. What is the difference between a primary key and a foreign key?
13. Can a table have multiple foreign keys? Can it have multiple primary keys?
14. What happens when an insert omits a column that has a default?
15. Why might a foreign-key insert fail?

## 14. Quick revision

- DDL defines structures; DML changes rows; DQL retrieves rows; DCL manages permissions; TCL manages transactions.
- A schema is a namespace; a table stores rows and columns.
- Use `CREATE`, `ALTER` and `DROP` to create, modify and remove objects.
- Use `NUMERIC(p,s)` for exact decimal values such as prices.
- Use `BOOLEAN`, `DATE` and appropriate timestamp types for their intended data.
- PostgreSQL identity: `GENERATED ... AS IDENTITY`; MySQL: `AUTO_INCREMENT`.
- `NULL` means unknown/missing; test it with `IS NULL`.
- `DEFAULT` applies when a value is omitted, not when explicit `NULL` is supplied.
- Constraints protect data quality and relationships.
- A primary key identifies a row; a foreign key enforces a relationship.
