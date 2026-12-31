# Day 6 — Expressions, Functions and Data Conversion

**Primary dialect:** PostgreSQL. MySQL differences are noted where they matter.

## 1. SQL expressions

An expression combines values, columns, operators and functions to produce a result.

### Arithmetic operators

| Operator | Meaning | Example |
|---|---|---|
| `+` | Addition | `price + 100` |
| `-` | Subtraction | `price - discount` |
| `*` | Multiplication | `price * stock` |
| `/` | Division | `revenue / quantity` |
| `%` | Remainder | `quantity % 2` |

```sql
SELECT
    product_name,
    price,
    stock,
    price * stock AS inventory_value,
    price * (1 - discount_percent / 100.0) AS sale_price
FROM products;
```

Multiplication and division are evaluated before addition and subtraction. Use parentheses to make the intended order clear. Use `100.0` rather than `100` when decimal division is required; integer division can discard fractional parts.

An expression involving `NULL` generally returns `NULL`. Do not replace missing values with zero unless zero is a meaningful substitute.

## 2. Data conversion with CAST

`CAST` converts an expression to another data type.

```sql
CAST(expression AS target_type)
```

PostgreSQL also supports the shorthand `expression::type`.

```sql
SELECT
    CAST('42' AS INTEGER),
    CAST('19.75' AS NUMERIC(8, 2)),
    CAST('2026-12-31' AS DATE),
    CAST(125 AS TEXT);

-- PostgreSQL shorthand
SELECT '19.75'::NUMERIC(8, 2);
```

| Conversion | Example |
|---|---|
| Text to integer | `CAST('42' AS INTEGER)` |
| Text to decimal | `CAST('19.75' AS NUMERIC(8,2))` |
| Number to text | `CAST(42 AS TEXT)` |
| Text to date | `CAST('2026-12-31' AS DATE)` |

A cast fails when the value is incompatible. For example, `'unknown'::INTEGER` raises an error.

### Safe conversion in PostgreSQL

There is no single portable `TRY_CAST` supported by all major SQL databases. In PostgreSQL, validate a value before casting:

```sql
SELECT
    raw_price,
    CASE
        WHEN TRIM(raw_price) ~ '^[0-9]+([.][0-9]+)?$'
        THEN CAST(TRIM(raw_price) AS NUMERIC(10, 2))
        ELSE NULL
    END AS price_numeric
FROM raw_products;
```

This pattern accepts non-negative integers and ordinary decimal values. It does not accept commas, currency symbols or scientific notation; normalise those formats separately. MySQL conversion behaviour and invalid-value handling can vary with SQL mode, so test conversions in the target database.

## 3. String functions

| Function | Input | Output / purpose | Example |
|---|---|---|---|
| `CONCAT(a,b,...)` | Two or more values | Joins values into one string | `CONCAT(first_name, ' ', last_name)` |
| `TRIM(text)` | Text | Removes leading/trailing spaces | `TRIM('  Alex  ')` → `Alex` |
| `LOWER(text)` | Text | Converts letters to lowercase | `LOWER('SQL')` → `sql` |
| `UPPER(text)` | Text | Converts letters to uppercase | `UPPER('sql')` → `SQL` |
| `SUBSTRING(text FROM start FOR length)` | Text, start, length | Extracts part of a string | `SUBSTRING('PRD-104' FROM 1 FOR 3)` → `PRD` |
| `REPLACE(text, old, new)` | Text, search, replacement | Replaces matching text | `REPLACE('A B',' ','-')` → `A-B` |

```sql
SELECT
    CONCAT('Asha', ' ', 'Patil') AS full_name,
    TRIM('  Asha Patil  ') AS trimmed_name,
    LOWER('Asha@Example.COM') AS email_lower,
    UPPER('prd-104') AS code_upper,
    SUBSTRING('PRD-104' FROM 5 FOR 3) AS code_number,
    REPLACE('PRD 104', ' ', '-') AS standard_code;
```

**NULL and dialect notes:**
- PostgreSQL `CONCAT` treats NULL arguments as empty strings. MySQL `CONCAT` returns NULL if any argument is NULL. Use `COALESCE` for predictable cross-dialect behaviour.
- PostgreSQL also supports `SUBSTRING(text, start, length)`. MySQL commonly uses that comma-separated form and supports `SUBSTR`.
- `TRIM` removes leading and trailing spaces, not spaces inside a name.
- `LOWER`, `UPPER`, `TRIM`, `SUBSTRING` and `REPLACE` return NULL when their input is NULL.

```sql
SELECT CONCAT(
    COALESCE(first_name, ''),
    ' ',
    COALESCE(last_name, '')
) AS full_name
FROM customers;
```

## 4. Numeric functions

| Function | Input | Output / purpose | Example |
|---|---|---|---|
| `ROUND(number, decimals)` | Number and decimal places | Rounds to requested precision | `ROUND(12.456, 2)` → `12.46` |
| `ABS(number)` | Number | Absolute value | `ABS(-25)` → `25` |

```sql
SELECT
    price,
    ROUND(price * 0.18, 2) AS estimated_tax,
    ABS(price - 1000) AS distance_from_1000
FROM products;
```

`ROUND(number)` rounds to a whole number; `ROUND(number, 2)` keeps two decimal places. Exact numeric and floating-point values can have different representation and rounding characteristics.

## 5. Standardising messy data

Common cleaning steps include trimming spaces, standardising case, normalising separators and converting text fields to numeric types.

```sql
SELECT
    INITCAP(TRIM(customer_name)) AS clean_name,
    LOWER(TRIM(email)) AS clean_email,
    UPPER(REPLACE(TRIM(product_code), ' ', '-')) AS clean_product_code
FROM raw_records;
```

`INITCAP` is available in PostgreSQL and capitalises the first letter of each word. It is not as universally portable as `LOWER` and `UPPER`.

### Derived columns

```sql
SELECT
    product_name,
    price,
    stock,
    ROUND(price * stock, 2) AS inventory_value,
    ROUND(price * (1 - discount_percent / 100.0), 2) AS sale_price
FROM products;
```

For data-cleaning workflows, preserve raw columns and create cleaned values separately. This keeps transformations traceable and makes invalid records easier to investigate.

## 6. Common mistakes

1. Casting dirty text directly can fail. Validate or clean it first.
2. Integer division may remove decimal precision. Use a decimal operand such as `100.0`.
3. PostgreSQL and MySQL do not handle NULL arguments to `CONCAT` identically.
4. `TRIM` does not remove internal spaces.
5. Do not replace invalid or missing values with zero without a business reason.
6. Inspect a transformation with `SELECT` before applying it permanently with `UPDATE`.
7. Check the result type and precision of calculated expressions.

## 7. Quick reference

```sql
SELECT price * stock AS inventory_value FROM products;
SELECT CAST('125.50' AS NUMERIC(10, 2));
SELECT '125.50'::NUMERIC(10, 2); -- PostgreSQL
SELECT CONCAT(first_name, ' ', last_name) FROM customers;
SELECT LOWER(TRIM(email)) FROM customers;
SELECT UPPER(REPLACE(TRIM(product_code), ' ', '-')) FROM products;
SELECT SUBSTRING(product_code FROM 1 FOR 3) FROM products;
SELECT ROUND(price, 2), ABS(price - 1000) FROM products;
```

**Day 6 takeaway:** Expressions derive values, functions transform values, and type conversion makes data suitable for calculations. Reliable cleaning starts by understanding and validating the raw format while preserving the original data.
