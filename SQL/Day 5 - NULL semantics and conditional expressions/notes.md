# Day 05: NULL Semantics and Conditional Expressions

**SQL dialect:** PostgreSQL  
**Practice dataset:** Reuse the `products` table created on Day 4.

---

## 1. What does NULL mean?

`NULL` represents a missing, unknown, or unavailable value. It does not mean:

- Zero (`0`)
- An empty string (`''`)
- A blank space (`' '`)
- `FALSE`

For example, a product may have a `NULL` rating because no rating has been recorded. This does not mean that its rating is zero.

```sql
SELECT product_name, rating
FROM products;
```

A NULL value is not an ordinary value. It represents the absence of a known value, so normal equality comparisons do not work with it.

## 2. Comparing values with NULL

Do not use `= NULL` or `<> NULL`.

```sql
-- Incorrect
SELECT *
FROM products
WHERE rating = NULL;

-- Correct: find missing ratings
SELECT *
FROM products
WHERE rating IS NULL;

-- Correct: find available ratings
SELECT *
FROM products
WHERE rating IS NOT NULL;
```

`IS NULL` and `IS NOT NULL` are the proper predicates for testing NULL values.

## 3. SQL's three-valued logic

SQL conditions can evaluate to three results:

- `TRUE`
- `FALSE`
- `UNKNOWN`

A comparison involving NULL usually produces `UNKNOWN`.

```sql
SELECT
    NULL = 10  AS comparison_result,
    NULL <> 10 AS not_equal_result,
    NULL = NULL AS null_comparison;
```

These expressions do not evaluate to TRUE. In particular, `NULL = NULL` is UNKNOWN, not TRUE.

A `WHERE` clause returns only rows for which the condition is TRUE. Rows for which the condition is FALSE or UNKNOWN are filtered out.

### Important logical behavior

| Expression | Result |
|---|---|
| `TRUE AND UNKNOWN` | UNKNOWN |
| `FALSE AND UNKNOWN` | FALSE |
| `TRUE OR UNKNOWN` | TRUE |
| `FALSE OR UNKNOWN` | UNKNOWN |
| `NOT UNKNOWN` | UNKNOWN |

Examples:

```sql
-- Rows with a rating greater than 4.
-- NULL ratings do not pass the filter.
SELECT *
FROM products
WHERE rating > 4;

-- This also excludes rows where rating is NULL.
SELECT *
FROM products
WHERE NOT (rating > 4);
```

The second query does not mean "rating is 4 or less, including missing ratings." To include missing ratings, state that requirement explicitly:

```sql
SELECT *
FROM products
WHERE rating <= 4
   OR rating IS NULL;
```

## 4. NULL in arithmetic and expressions

Arithmetic involving NULL normally produces NULL.

```sql
SELECT
    product_name,
    price,
    discount,
    price * discount / 100 AS discount_amount
FROM products;
```

If an operand is NULL, the resulting expression is NULL. Avoid treating missing data as zero unless that interpretation is appropriate for the business problem.

For example, `COALESCE` can provide a fallback value:

```sql
SELECT
    product_name,
    COALESCE(rating, 0) AS rating_with_fallback
FROM products;
```

This displays zero for missing ratings; it does not update the stored rating. Also, a fallback of zero may be misleading if zero is a real rating value.

## 5. COALESCE

`COALESCE` returns the first argument that is not NULL.

```sql
SELECT
    product_name,
    COALESCE(brand, 'Unknown brand') AS brand_name
FROM products;
```

It checks arguments from left to right:

```sql
SELECT COALESCE(NULL, NULL, 'Available', 'Later value');
```

The result is `'Available'`.

All arguments should be convertible to a common data type.

**Use cases:**
- Display a fallback label for missing text.
- Use a default value in a calculation when justified.
- Choose the first available value from several columns.

## 6. NULLIF

`NULLIF(value1, value2)` returns NULL if the two arguments are equal. Otherwise, it returns `value1`.

```sql
SELECT NULLIF(10, 10); -- NULL
SELECT NULLIF(10, 5);  -- 10
```

A common use is avoiding division by zero:

```sql
SELECT
    total_sales / NULLIF(order_count, 0) AS average_order_value
FROM sales_summary;
```

If `order_count` is zero, `NULLIF` returns NULL and the division result is NULL instead of causing a division-by-zero error.

## 7. CASE expressions

`CASE` adds conditional logic to a query. It returns a value based on the first matching condition.

### Searched CASE

Use this form when conditions are comparisons or logical expressions.

```sql
SELECT
    product_name,
    price,
    CASE
        WHEN price >= 20000 THEN 'Premium'
        WHEN price >= 5000 THEN 'Mid-range'
        ELSE 'Budget'
    END AS price_segment
FROM products;
```

Conditions are checked from top to bottom. The first TRUE condition is selected. If no condition is TRUE, the `ELSE` result is used. If `ELSE` is omitted and no condition matches, the result is NULL.

### Simple CASE

Use this form to compare one expression with several possible values.

```sql
SELECT
    product_name,
    category,
    CASE category
        WHEN 'Electronics' THEN 'Tech'
        WHEN 'Clothing' THEN 'Apparel'
        ELSE 'Other'
    END AS category_group
FROM products;
```

### CASE with NULL

A simple CASE does not match NULL using `WHEN NULL`, because equality with NULL is not TRUE.

Use `IS NULL` in a searched CASE:

```sql
SELECT
    product_name,
    CASE
        WHEN rating IS NULL THEN 'Not rated'
        WHEN rating >= 4.5 THEN 'Excellent'
        WHEN rating >= 4.0 THEN 'Good'
        ELSE 'Needs improvement'
    END AS rating_status
FROM products;
```

## 8. Combining CASE and COALESCE

Use `COALESCE` for a straightforward fallback. Use `CASE` when the output depends on multiple conditions.

```sql
SELECT
    product_name,
    COALESCE(brand, 'Brand not provided') AS brand_display,
    CASE
        WHEN stock = 0 THEN 'Out of stock'
        WHEN stock < 10 THEN 'Low stock'
        ELSE 'Available'
    END AS stock_status
FROM products;
```

These expressions affect the query output only; they do not change the underlying table.

## 9. IS DISTINCT FROM and IS NOT DISTINCT FROM

PostgreSQL provides NULL-safe comparison operators.

- `IS DISTINCT FROM` treats NULL as a comparable state and always returns TRUE or FALSE.
- `IS NOT DISTINCT FROM` is the NULL-safe equivalent of equality.

```sql
SELECT NULL IS DISTINCT FROM NULL; -- FALSE
SELECT NULL IS DISTINCT FROM 5;    -- TRUE
SELECT 5 IS NOT DISTINCT FROM 5;   -- TRUE
SELECT NULL IS NOT DISTINCT FROM NULL; -- TRUE
```

These are useful when comparing values where NULL should be treated as equal to another NULL.

**Dialect note:** PostgreSQL supports these operators. MySQL has the NULL-safe equality operator `<=>`, for example `a <=> b`.

## 10. NULL and aggregate functions

Most aggregate functions ignore NULL input values.

```sql
SELECT
    COUNT(*) AS total_rows,
    COUNT(rating) AS rows_with_rating,
    AVG(rating) AS average_rating
FROM products;
```

- `COUNT(*)` counts all rows.
- `COUNT(rating)` counts only rows where rating is not NULL.
- `AVG(rating)` calculates the average using non-NULL ratings.

Do not assume missing values are treated as zero by aggregate functions. If you use `COALESCE` inside an aggregate, you are explicitly choosing a replacement value:

```sql
SELECT AVG(COALESCE(rating, 0))
FROM products;
```

This may produce a different and potentially misleading average. Choose the treatment based on the meaning of the missing data.

## 11. Common mistakes to avoid

1. Using `= NULL` instead of `IS NULL`.
2. Assuming `NULL = NULL` is TRUE.
3. Assuming `NOT (condition)` includes rows where the condition is UNKNOWN.
4. Replacing every NULL with zero without considering what zero means.
5. Forgetting that `COALESCE` returns the first non-NULL argument.
6. Forgetting that `NULLIF(a, b)` returns NULL when `a = b`.
7. Putting CASE conditions in the wrong order; the first matching WHEN wins.
8. Using `WHEN NULL` in a simple CASE; use a searched CASE with `IS NULL`.
9. Assuming `COUNT(column)` counts NULL values; it does not.
10. Confusing a display fallback with a data update. COALESCE and CASE do not modify stored records.

## 12. Quick reference

```sql
-- NULL tests
column_name IS NULL
column_name IS NOT NULL

-- First non-NULL value
COALESCE(value1, value2, fallback_value)

-- Return NULL when two values are equal
NULLIF(value1, value2)

-- Conditional output
CASE
    WHEN condition1 THEN result1
    WHEN condition2 THEN result2
    ELSE default_result
END

-- NULL-safe comparison (PostgreSQL)
value1 IS DISTINCT FROM value2
value1 IS NOT DISTINCT FROM value2

-- Count all rows vs non-NULL values
COUNT(*)
COUNT(column_name)
```

**Practice:** Run `setup.sql` from Day 4 if the `products` table is not already available, then attempt the questions in `practice.sql`.
