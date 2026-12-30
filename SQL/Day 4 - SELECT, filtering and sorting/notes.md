# Day 04: SELECT, Filtering and Sorting

**SQL Dialect:** PostgreSQL  
**Dataset:** Retail Products

---

## 1. Introduction to SELECT

The `SELECT` statement is used to retrieve data from database tables.

It is one of the most frequently used SQL commands because it allows us to examine and analyse stored information without modifying the original records.

### Basic Syntax

```sql
SELECT column1, column2
FROM table_name;
```

Example:

```sql
SELECT product_name, price
FROM products;
```

This retrieves only the product names and prices from the products table.

### 1.1 Select All Columns

Use the asterisk (`*`) to retrieve all columns.

```sql
SELECT *
FROM products;
```

This returns every column and record in the table.

**Best practice:** Select only the columns you need instead of always using `SELECT *`, especially when working with large datasets.

### 1.2 Select Specific Columns

```sql
SELECT
    product_id,
    product_name,
    category,
    price
FROM products;
```

Only the specified columns are returned.

### 1.3 Select Calculated Values

You can perform calculations directly inside SELECT.

```sql
SELECT
    product_name,
    price,
    price * 0.10 AS discount_amount
FROM products;
```

Here, SQL calculates 10% of each product's price.

The calculation does not modify the original price stored in the table.

---

## 2. Column Aliases

An alias provides a temporary alternative name to a column or calculated expression in query results.

Aliases improve readability and make reports easier to understand.

### Syntax

```sql
SELECT column_name AS alias_name
FROM table_name;
```

Example:

```sql
SELECT
    product_name AS Product,
    price AS Product_Price
FROM products;
```

The output displays the column headings as `Product` and `Product_Price`.

### 2.1 Alias Without AS

The `AS` keyword is optional.

```sql
SELECT
    product_name Product,
    price Product_Price
FROM products;
```

Both forms are valid.

### 2.2 Alias for Calculated Columns

```sql
SELECT
    product_name,
    price,
    price * 0.90 AS discounted_price
FROM products;
```

The alias `discounted_price` represents the calculated result.

### 2.3 Aliases with Spaces

In PostgreSQL, use double quotes for aliases containing spaces.

```sql
SELECT
    product_name AS "Product Name",
    price AS "Selling Price"
FROM products;
```

**Important:** A SELECT alias generally cannot be referenced in the WHERE clause because WHERE is logically processed before SELECT.

---

## 3. DISTINCT – Removing Duplicate Values

The `DISTINCT` keyword returns unique records by eliminating duplicate combinations from the result.

### 3.1 DISTINCT on One Column

```sql
SELECT DISTINCT category
FROM products;
```

If multiple products belong to the same category, that category appears only once.

### 3.2 DISTINCT on Multiple Columns

```sql
SELECT DISTINCT category, brand
FROM products;
```

This returns unique combinations of category and brand.

For example:

| category | brand |
|---|---|
| Electronics | Samsung |
| Electronics | Sony |
| Clothing | Nike |
| Clothing | Nike |

The final result contains only three unique combinations.

**Important:** When DISTINCT is applied to multiple columns, SQL checks the uniqueness of the entire combination, not each column independently.

---

## 4. WHERE – Filtering Records

The `WHERE` clause filters records based on a specified condition.

Only records satisfying the condition are returned.

### Syntax

```sql
SELECT column_names
FROM table_name
WHERE condition;
```

Example:

```sql
SELECT *
FROM products
WHERE price > 1000;
```

This returns products with prices greater than 1000.

### 4.1 Comparison Operators

Comparison operators are used to compare values.

| Operator | Meaning | Example |
|---|---|---|
| `=` | Equal to | `price = 1000` |
| `<>` | Not equal to | `price <> 1000` |
| `!=` | Not equal to | `price != 1000` |
| `>` | Greater than | `price > 1000` |
| `<` | Less than | `price < 1000` |
| `>=` | Greater than or equal to | `price >= 1000` |
| `<=` | Less than or equal to | `price <= 1000` |

Examples:

```sql
-- Products costing exactly 500.
SELECT *
FROM products
WHERE price = 500;

-- Products costing more than 1000.
SELECT *
FROM products
WHERE price > 1000;

-- Products with stock below 20.
SELECT *
FROM products
WHERE stock_quantity < 20;

-- Products that are not active.
SELECT *
FROM products
WHERE is_active = FALSE;
```

---

## 5. Logical Operators

Logical operators combine multiple conditions in a WHERE clause.

The three main operators are:

- AND
- OR
- NOT

### 5.1 AND Operator

AND returns records only when all specified conditions are true.

```sql
SELECT *
FROM products
WHERE category = 'Electronics'
AND price > 1000;
```

Both conditions must be satisfied.

Example:

| Product | Category | Price | Selected? |
|---|---|---:|---|
| Smartphone | Electronics | 15000 | Yes |
| Keyboard | Electronics | 800 | No |
| Shoes | Clothing | 2000 | No |

### 5.2 OR Operator

OR returns records when at least one condition is true.

```sql
SELECT *
FROM products
WHERE category = 'Electronics'
OR category = 'Clothing';
```

Products belonging to either category are returned.

### 5.3 NOT Operator

NOT reverses a condition.

```sql
SELECT *
FROM products
WHERE NOT category = 'Electronics';
```

This returns products that do not belong to Electronics, excluding rows where category is NULL because the condition is unknown for those rows.

Another example:

```sql
SELECT *
FROM products
WHERE NOT is_active;
```

This returns inactive products.

---

## 6. Operator Precedence

When multiple operators are used in the same SQL condition, SQL follows a precedence order.

Consider:

```sql
SELECT *
FROM products
WHERE category = 'Electronics'
OR category = 'Clothing'
AND price > 1000;
```

SQL evaluates AND before OR.

Therefore, this is interpreted as:

```sql
SELECT *
FROM products
WHERE category = 'Electronics'
OR (
    category = 'Clothing'
    AND price > 1000
);
```

This means:

- All Electronics products are selected, regardless of price.
- Clothing products are selected only when their price exceeds 1000.

### 6.1 Use Parentheses for Clarity

If you want both categories to have a price greater than 1000, write:

```sql
SELECT *
FROM products
WHERE (
    category = 'Electronics'
    OR category = 'Clothing'
)
AND price > 1000;
```

Parentheses make the intended evaluation explicit.

### Common Operator Precedence

For the operators covered in this lesson, a useful simplified order is:

| Priority | Operators |
|---:|---|
| 1 | Parentheses |
| 2 | Arithmetic operators |
| 3 | Comparison operators and predicates such as IN, BETWEEN, LIKE |
| 4 | NOT |
| 5 | AND |
| 6 | OR |

**Remember:** AND has higher precedence than OR.

When conditions become complicated, use parentheses rather than relying on memory.

---

## 7. IN Operator

The `IN` operator checks whether a value matches any value in a specified list.

It is a shorter alternative to writing multiple OR conditions.

### Without IN

```sql
SELECT *
FROM products
WHERE category = 'Electronics'
OR category = 'Clothing'
OR category = 'Furniture';
```

### Using IN

```sql
SELECT *
FROM products
WHERE category IN (
    'Electronics',
    'Clothing',
    'Furniture'
);
```

Both queries select products from the three specified categories.

### 7.1 NOT IN

NOT IN excludes the specified values.

```sql
SELECT *
FROM products
WHERE category NOT IN (
    'Electronics',
    'Clothing'
);
```

**Important NULL behaviour:** If the list supplied to NOT IN contains NULL, the comparison may produce UNKNOWN rather than TRUE for otherwise non-matching records. Avoid NULL values in NOT IN lists unless you deliberately account for this behaviour.

---

## 8. BETWEEN Operator

The `BETWEEN` operator checks whether a value falls within a specified range.

It includes both boundary values.

### Syntax

```sql
SELECT *
FROM table_name
WHERE column_name BETWEEN lower_value AND upper_value;
```

Example:

```sql
SELECT *
FROM products
WHERE price BETWEEN 500 AND 2000;
```

This returns products whose prices are between 500 and 2000, including both 500 and 2000.

### 8.1 NOT BETWEEN

```sql
SELECT *
FROM products
WHERE price NOT BETWEEN 500 AND 2000;
```

This returns products outside the specified range, excluding NULL prices.

### 8.2 BETWEEN with Dates

```sql
SELECT *
FROM orders
WHERE order_date BETWEEN DATE '2026-01-01'
                      AND DATE '2026-01-31';
```

For timestamp columns, be careful: BETWEEN includes the exact upper boundary. If you want the entire month when timestamps include times, a half-open interval is often better:

```sql
WHERE order_date >= TIMESTAMP '2026-01-01 00:00:00'
  AND order_date <  TIMESTAMP '2026-02-01 00:00:00';
```

---

## 9. LIKE and ILIKE – Pattern Matching

LIKE is used to search for text patterns.

It is useful when you do not know the complete value you are searching for.

### Wildcard Characters

| Wildcard | Meaning | Example |
|---|---|---|
| `%` | Any number of characters, including zero | `'Sam%'` |
| `_` | Exactly one character | `'P_ne'` |

### 9.1 Starts With a Pattern

```sql
SELECT *
FROM products
WHERE product_name LIKE 'S%';
```

Returns product names beginning with S.

### 9.2 Ends With a Pattern

```sql
SELECT *
FROM products
WHERE product_name LIKE '%e';
```

Returns product names ending with e.

### 9.3 Contains a Pattern

```sql
SELECT *
FROM products
WHERE product_name LIKE '%phone%';
```

Returns product names containing the word phone.

### 9.4 Single Character Matching

```sql
SELECT *
FROM products
WHERE product_name LIKE 'P_ne';
```

Matches four-character names such as `Pane` or `Pine`.

### 9.5 ILIKE – Case-Insensitive Search

PostgreSQL provides ILIKE for case-insensitive pattern matching.

```sql
SELECT *
FROM products
WHERE product_name ILIKE '%PHONE%';
```

This can match `Smartphone`, `Phone Case` and other names containing phone, regardless of letter case.

### 9.6 NOT LIKE

```sql
SELECT *
FROM products
WHERE product_name NOT LIKE 'S%';
```

Returns names that do not start with S, excluding NULL product names.

**PostgreSQL vs MySQL:**

- PostgreSQL supports both LIKE and ILIKE.
- MySQL LIKE is often case-insensitive depending on the column's collation.
- MySQL does not provide PostgreSQL's ILIKE operator.

---

## 10. NULL Values and NULL Checks

NULL represents a missing, unknown or unavailable value.

It is not the same as:

- Zero
- An empty string
- FALSE
- A normal text value such as 'NULL'

### 10.1 IS NULL

Use IS NULL to find missing values.

```sql
SELECT *
FROM products
WHERE rating IS NULL;
```

Returns products without a recorded rating.

### 10.2 IS NOT NULL

Use IS NOT NULL to find available values.

```sql
SELECT *
FROM products
WHERE rating IS NOT NULL;
```

Returns products with a recorded rating.

### 10.3 Why Does = NULL Not Work?

Incorrect:

```sql
SELECT *
FROM products
WHERE rating = NULL;
```

This does not correctly identify NULL values.

Correct:

```sql
SELECT *
FROM products
WHERE rating IS NULL;
```

### 10.4 NULL and Logical Conditions

SQL uses three-valued logic:

1. TRUE
2. FALSE
3. UNKNOWN

For example:

```sql
SELECT *
FROM products
WHERE rating > 4;
```

If rating is NULL, SQL cannot determine whether it is greater than 4. The result is UNKNOWN, so that row is not returned by WHERE.

**Important:** WHERE retains only records for which the condition evaluates to TRUE.

---

## 11. ORDER BY – Sorting Records

ORDER BY sorts query results using one or more columns.

### 11.1 Ascending Order

```sql
SELECT *
FROM products
ORDER BY price ASC;
```

ASC sorts values from smallest to largest.

ASC is the default sorting direction.

Therefore:

```sql
ORDER BY price;
```

is equivalent to:

```sql
ORDER BY price ASC;
```

### 11.2 Descending Order

```sql
SELECT *
FROM products
ORDER BY price DESC;
```

DESC sorts values from largest to smallest.

### 11.3 Sorting by Multiple Columns

```sql
SELECT *
FROM products
ORDER BY category ASC, price DESC;
```

SQL first sorts by category alphabetically.

Within each category, products are sorted by price from highest to lowest.

### 11.4 Sorting Using Column Position

You can also refer to selected columns by their position.

```sql
SELECT product_name, price
FROM products
ORDER BY 2 DESC;
```

Here, 2 refers to the second selected column, price.

Although this works, using column names is generally more readable.

### 11.5 NULL Sorting in PostgreSQL

PostgreSQL allows explicit control over where NULL values appear.

```sql
SELECT *
FROM products
ORDER BY rating DESC NULLS LAST;
```

This sorts higher ratings first and puts missing ratings at the end.

PostgreSQL defaults:

- ASC: NULLS LAST
- DESC: NULLS FIRST

---

## 12. LIMIT and OFFSET

LIMIT restricts the number of records returned.

OFFSET skips a specified number of records before returning results.

### 12.1 LIMIT

```sql
SELECT *
FROM products
LIMIT 5;
```

Returns a maximum of five records.

### 12.2 OFFSET

```sql
SELECT *
FROM products
OFFSET 5;
```

Skips the first five records and returns the remaining records.

### 12.3 LIMIT with OFFSET

```sql
SELECT *
FROM products
ORDER BY price DESC
LIMIT 5 OFFSET 5;
```

This:

1. Sorts products by price from highest to lowest.
2. Skips the first five products.
3. Returns the next five products.

### 12.4 Pagination Example

Pagination divides a large dataset into smaller pages.

Suppose each page should display five products.

| Page | LIMIT | OFFSET |
|---|---:|---:|
| 1 | 5 | 0 |
| 2 | 5 | 5 |
| 3 | 5 | 10 |
| 4 | 5 | 15 |

Formula:

```text
OFFSET = (Page Number - 1) * Page Size
```

Example for page 3:

```sql
SELECT *
FROM products
ORDER BY product_id
LIMIT 5 OFFSET 10;
```

**Important:** Always use ORDER BY when using LIMIT and OFFSET for pagination. Without a defined sort order, the records returned may not be consistent between executions.

---

## 13. SQL Logical Processing Order

SQL queries are not necessarily evaluated in the same order in which their clauses are written.

Consider:

```sql
SELECT category, AVG(price) AS average_price
FROM products
WHERE is_active = TRUE
GROUP BY category
HAVING AVG(price) > 1000
ORDER BY average_price DESC
LIMIT 5;
```

The logical processing order is:

| Order | Clause | Purpose |
|---:|---|---|
| 1 | FROM | Identify the source table |
| 2 | WHERE | Filter individual records |
| 3 | GROUP BY | Group records |
| 4 | HAVING | Filter groups |
| 5 | SELECT | Generate selected columns and expressions |
| 6 | DISTINCT | Remove duplicate result rows |
| 7 | ORDER BY | Sort the result |
| 8 | LIMIT / OFFSET | Restrict and paginate the result |

GROUP BY and HAVING are included here as part of the broader SQL processing model; they will be covered in more detail in later lessons.

### Why Is This Important?

Consider:

```sql
SELECT
    product_name,
    price * 0.90 AS discounted_price
FROM products
WHERE discounted_price < 1000;
```

This generally fails because discounted_price is a SELECT alias and WHERE is logically processed before SELECT.

Correct approach:

```sql
SELECT
    product_name,
    price * 0.90 AS discounted_price
FROM products
WHERE price * 0.90 < 1000;
```

Or use a subquery:

```sql
SELECT *
FROM (
    SELECT
        product_name,
        price * 0.90 AS discounted_price
    FROM products
) AS discounted_products
WHERE discounted_price < 1000;
```

---

# 14. Practical Dataset: Retail Products

Use this dataset for all Day 4 examples and practice questions.

## Table Structure

Table name: `products`

| Column | Data Type | Description |
|---|---|---|
| product_id | INT | Unique product identifier |
| product_name | VARCHAR(100) | Product name |
| category | VARCHAR(50) | Product category |
| brand | VARCHAR(50) | Product brand |
| price | DECIMAL(10,2) | Product selling price |
| stock_quantity | INT | Available stock |
| rating | DECIMAL(2,1) | Customer rating |
| discount_percent | DECIMAL(5,2) | Discount percentage |
| is_active | BOOLEAN | Product availability |

## Sample Dataset

The following records are illustrative practice data.

| ID | Product | Category | Brand | Price | Stock | Rating | Discount | Active |
|---:|---|---|---|---:|---:|---:|---:|---|
| 1 | Smartphone | Electronics | Samsung | 25000 | 15 | 4.5 | 10 | TRUE |
| 2 | Laptop | Electronics | Dell | 55000 | 8 | 4.7 | 5 | TRUE |
| 3 | Headphones | Electronics | Sony | 2500 | 30 | 4.2 | 15 | TRUE |
| 4 | T-Shirt | Clothing | Nike | 799 | 50 | 4.0 | 20 | TRUE |
| 5 | Jeans | Clothing | Levi's | 1999 | 25 | 4.3 | 10 | TRUE |
| 6 | Office Chair | Furniture | IKEA | 6500 | 12 | 4.1 | 8 | TRUE |
| 7 | Dining Table | Furniture | IKEA | 15000 | 5 | NULL | 12 | TRUE |
| 8 | Smart Watch | Electronics | Samsung | 4500 | 18 | 4.4 | 15 | TRUE |
| 9 | Running Shoes | Clothing | Adidas | 2999 | 20 | 4.6 | 25 | FALSE |
| 10 | Coffee Maker | Appliances | Philips | 3500 | 10 | 3.9 | 5 | TRUE |
| 11 | Water Bottle | Accessories | Milton | 499 | 100 | 4.0 | 0 | TRUE |
| 12 | Backpack | Accessories | Wildcraft | 1499 | 0 | NULL | 10 | FALSE |

## Setup SQL

```sql
CREATE TABLE products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(50),
    brand VARCHAR(50),
    price DECIMAL(10,2),
    stock_quantity INT,
    rating DECIMAL(2,1),
    discount_percent DECIMAL(5,2),
    is_active BOOLEAN
);

INSERT INTO products (
    product_id,
    product_name,
    category,
    brand,
    price,
    stock_quantity,
    rating,
    discount_percent,
    is_active
)
VALUES
    (1, 'Smartphone', 'Electronics', 'Samsung', 25000, 15, 4.5, 10, TRUE),
    (2, 'Laptop', 'Electronics', 'Dell', 55000, 8, 4.7, 5, TRUE),
    (3, 'Headphones', 'Electronics', 'Sony', 2500, 30, 4.2, 15, TRUE),
    (4, 'T-Shirt', 'Clothing', 'Nike', 799, 50, 4.0, 20, TRUE),
    (5, 'Jeans', 'Clothing', 'Levi''s', 1999, 25, 4.3, 10, TRUE),
    (6, 'Office Chair', 'Furniture', 'IKEA', 6500, 12, 4.1, 8, TRUE),
    (7, 'Dining Table', 'Furniture', 'IKEA', 15000, 5, NULL, 12, TRUE),
    (8, 'Smart Watch', 'Electronics', 'Samsung', 4500, 18, 4.4, 15, TRUE),
    (9, 'Running Shoes', 'Clothing', 'Adidas', 2999, 20, 4.6, 25, FALSE),
    (10, 'Coffee Maker', 'Appliances', 'Philips', 3500, 10, 3.9, 5, TRUE),
    (11, 'Water Bottle', 'Accessories', 'Milton', 499, 100, 4.0, 0, TRUE),
    (12, 'Backpack', 'Accessories', 'Wildcraft', 1499, 0, NULL, 10, FALSE);
```

---

# 15. Practical Query Examples

### Example 1: Display all active products

```sql
SELECT *
FROM products
WHERE is_active = TRUE;
```

### Example 2: Display products costing more than 2000

```sql
SELECT product_name, price
FROM products
WHERE price > 2000;
```

### Example 3: Display products from Electronics and Clothing

```sql
SELECT product_name, category
FROM products
WHERE category IN ('Electronics', 'Clothing');
```

### Example 4: Find products priced between 1000 and 5000

```sql
SELECT product_name, price
FROM products
WHERE price BETWEEN 1000 AND 5000;
```

### Example 5: Find product names containing 'phone'

```sql
SELECT product_name
FROM products
WHERE product_name ILIKE '%phone%';
```

### Example 6: Find products with missing ratings

```sql
SELECT product_name, rating
FROM products
WHERE rating IS NULL;
```

### Example 7: Find the five most expensive products

```sql
SELECT product_name, price
FROM products
ORDER BY price DESC
LIMIT 5;
```

### Example 8: Display products with stock greater than 10, sorted by rating

```sql
SELECT product_name, stock_quantity, rating
FROM products
WHERE stock_quantity > 10
ORDER BY rating DESC NULLS LAST;
```

---

# 16. Common Mistakes to Avoid

### Mistake 1: Using = NULL

Incorrect:

```sql
WHERE rating = NULL;
```

Correct:

```sql
WHERE rating IS NULL;
```

### Mistake 2: Forgetting Parentheses

Incorrect when both categories should satisfy the price condition:

```sql
WHERE category = 'Electronics'
OR category = 'Clothing'
AND price > 1000;
```

Correct:

```sql
WHERE (
    category = 'Electronics'
    OR category = 'Clothing'
)
AND price > 1000;
```

### Mistake 3: Using DISTINCT Unnecessarily

```sql
SELECT DISTINCT *
FROM products;
```

This only removes rows that are identical across all selected columns. It does not remove products with repeated categories.

To get unique categories:

```sql
SELECT DISTINCT category
FROM products;
```

### Mistake 4: Forgetting DESC

```sql
ORDER BY price;
```

This sorts in ascending order, not descending.

### Mistake 5: Using LIMIT Without ORDER BY

```sql
SELECT *
FROM products
LIMIT 5;
```

This does not guarantee that you receive the five most expensive products.

Correct:

```sql
SELECT *
FROM products
ORDER BY price DESC
LIMIT 5;
```

### Mistake 6: Confusing % and _ in LIKE

- `%` matches any number of characters.
- `_` matches exactly one character.

### Mistake 7: Expecting NULL to Behave Like Zero

NULL means unknown or missing, not zero. Comparisons with NULL generally produce UNKNOWN.

---

# 17. Day 4 Practice Problems

Use the `products` table created in Section 14.

Try solving these questions independently using SELECT, WHERE, ORDER BY, DISTINCT, LIMIT and other concepts covered in this lesson.

## A. Basic SELECT and DISTINCT

**1.** Display the product name, category, brand and price of all products.

**2.** Display all unique product categories available in the dataset.

**3.** Display product names and their prices with the column heading `Product Name` and `Selling Price`.

## B. Filtering with WHERE

**4.** Find all products with a price greater than 3000.

**5.** Find all active products belonging to the Electronics category.

**6.** Find products belonging to Electronics, Clothing or Accessories using IN.

**7.** Find products with prices between 1000 and 10000, including both boundaries.

**8.** Find all products whose names contain the word 'phone', regardless of case.

## C. NULL and Multiple Conditions

**9.** Find all products whose rating is NULL.

**10.** Find all products with a rating greater than 4.0 and stock quantity greater than 10.

**11.** Find active Electronics products costing more than 20000 OR active Clothing products costing more than 1500.

## D. Sorting and Pagination

**12.** Display the three most expensive active products, sorted by price in descending order. If prices are tied, sort by product name alphabetically.

---

# 18. Quick Revision

| Concept | Syntax |
|---|---|
| Select columns | `SELECT col1, col2 FROM table;` |
| Select everything | `SELECT * FROM table;` |
| Alias | `SELECT price AS selling_price` |
| Unique values | `SELECT DISTINCT category` |
| Filter | `WHERE price > 1000` |
| Multiple conditions | `WHERE condition1 AND condition2` |
| Alternative conditions | `WHERE condition1 OR condition2` |
| Exclude condition | `WHERE NOT condition` |
| Match a list | `WHERE category IN (...)` |
| Range | `WHERE price BETWEEN 1000 AND 5000` |
| Pattern matching | `WHERE name LIKE 'S%'` |
| Case-insensitive matching | `WHERE name ILIKE '%phone%'` |
| Missing values | `WHERE rating IS NULL` |
| Non-missing values | `WHERE rating IS NOT NULL` |
| Ascending sort | `ORDER BY price ASC` |
| Descending sort | `ORDER BY price DESC` |
| Limit results | `LIMIT 5` |
| Skip records | `OFFSET 5` |

## Official PostgreSQL References

- SELECT: https://www.postgresql.org/docs/current/sql-select.html
- Comparison Functions and Operators: https://www.postgresql.org/docs/current/functions-comparison.html
- Pattern Matching: https://www.postgresql.org/docs/current/functions-matching.html
- Logical Operators: https://www.postgresql.org/docs/current/functions-logical.html

