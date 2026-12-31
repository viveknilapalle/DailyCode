-- ============================================================
-- DAY 06: EXPRESSIONS, FUNCTIONS AND DATA CONVERSION
-- PostgreSQL | Self-contained practice file
-- ============================================================

-- PART 1: SETUP
DROP TABLE IF EXISTS raw_customers;
DROP TABLE IF EXISTS raw_products;

CREATE TABLE raw_customers (
    customer_id INTEGER PRIMARY KEY,
    first_name TEXT,
    last_name TEXT,
    email TEXT,
    phone TEXT,
    city TEXT
);

INSERT INTO raw_customers VALUES
(1, '  Asha ', 'PATIL  ', ' ASHA.PATIL@MAIL.COM ', '98765 43210', ' Pune '),
(2, 'rohan', ' deshmukh', 'ROHAN@EXAMPLE.COM', ' 98220-11223 ', 'MUMBAI'),
(3, '  MEERA', 'Joshi ', 'meera.joshi@example.com  ', NULL, ' nashik'),
(4, 'KABIR ', ' shaikh ', ' kabir.shaikh@Example.com', '020-445566', 'Pune'),
(5, 'neha', NULL, ' NEHA@MAIL.COM ', ' 90000 11111 ', ' AURANGABAD '),
(6, '  arjun  ', 'KULKARNI', 'arjun.kulkarni@example.com', '', 'Nagpur');

CREATE TABLE raw_products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    product_code TEXT,
    raw_price TEXT,
    raw_stock TEXT,
    discount_percent TEXT,
    category TEXT
);

INSERT INTO raw_products VALUES
(101, '  Wireless Mouse ', 'prd 101', '799.50', '25', '10', ' electronics '),
(102, 'KEYBOARD', 'Prd-102 ', ' 1299 ', '15', '5', 'ELECTRONICS'),
(103, ' usb cable ', 'USB  103', '299.00', '100', '0', ' accessories '),
(104, 'Laptop Stand', 'prd_104', '1,499.00', '12', '15', 'Accessories'),
(105, 'Monitor', ' PRD-105', '8999.99', '8', '10', ' electronics'),
(106, 'Desk Lamp ', 'lamp-106 ', 'invalid', '20', '5', 'Home'),
(107, 'Notebook', 'NOTE 107', '120', 'unknown', '0', ' stationery '),
(108, '  Headphones', 'prd-108  ', '2499.90', '0', '20', 'Electronics'),
(109, 'Phone Case', 'case-109', '499', '35', 'ten', 'ACCESSORIES'),
(110, NULL, 'prd-110', '650.00', '18', '5', 'Home');

-- Verify sample data
SELECT * FROM raw_customers ORDER BY customer_id;
SELECT * FROM raw_products ORDER BY product_id;


-- PART 2: PRACTICE QUESTIONS AND SOLUTIONS

-- Q1. Join first_name and last_name with a single space.
SELECT
    customer_id,
    CONCAT(TRIM(first_name), ' ', TRIM(COALESCE(last_name, ''))) AS full_name
FROM raw_customers
ORDER BY customer_id;


-- Q2. Standardise customer names with clean spaces and title case.
-- INITCAP is PostgreSQL-specific.
SELECT
    customer_id,
    INITCAP(TRIM(CONCAT(COALESCE(first_name, ''), ' ', COALESCE(last_name, ''))))
        AS standardised_name
FROM raw_customers
ORDER BY customer_id;


-- Q3. Trim customer emails and convert them to lowercase.
SELECT customer_id, LOWER(TRIM(email)) AS clean_email
FROM raw_customers
ORDER BY customer_id;


-- Q4. Standardise product codes: trim, uppercase, replace spaces
-- and underscores with hyphens.
SELECT
    product_id,
    product_code AS original_code,
    REPLACE(REPLACE(UPPER(TRIM(product_code)), ' ', '-'), '_', '-') AS clean_code
FROM raw_products
ORDER BY product_id;


-- Q5. Extract the first three characters of each product code.
SELECT
    product_id,
    SUBSTRING(UPPER(TRIM(product_code)) FROM 1 FOR 3) AS code_prefix
FROM raw_products
ORDER BY product_id;


-- Q6. Convert raw_price to NUMERIC(10,2); invalid values become NULL.
-- PostgreSQL validation pattern for ordinary non-negative decimals.
SELECT
    product_id,
    raw_price,
    CASE
        WHEN TRIM(raw_price) ~ '^[0-9]+([.][0-9]+)?$'
        THEN CAST(TRIM(raw_price) AS NUMERIC(10, 2))
        ELSE NULL
    END AS price_numeric
FROM raw_products
ORDER BY product_id;


-- Q7. Convert raw_stock to INTEGER safely; 'unknown' becomes NULL.
SELECT
    product_id,
    raw_stock,
    CASE
        WHEN TRIM(raw_stock) ~ '^[0-9]+$'
        THEN CAST(TRIM(raw_stock) AS INTEGER)
        ELSE NULL
    END AS stock_numeric
FROM raw_products
ORDER BY product_id;


-- Q8. Convert discount_percent safely; 'ten' becomes NULL.
SELECT
    product_id,
    discount_percent,
    CASE
        WHEN TRIM(discount_percent) ~ '^[0-9]+([.][0-9]+)?$'
        THEN CAST(TRIM(discount_percent) AS NUMERIC(5, 2))
        ELSE NULL
    END AS discount_numeric
FROM raw_products
ORDER BY product_id;


-- Q9. Calculate inventory value (price * stock).
-- The result is NULL if either source value is invalid.
WITH cleaned AS (
    SELECT
        product_id,
        CASE WHEN TRIM(raw_price) ~ '^[0-9]+([.][0-9]+)?$'
             THEN CAST(TRIM(raw_price) AS NUMERIC(10, 2)) END AS price,
        CASE WHEN TRIM(raw_stock) ~ '^[0-9]+$'
             THEN CAST(TRIM(raw_stock) AS INTEGER) END AS stock
    FROM raw_products
)
SELECT product_id, price, stock, ROUND(price * stock, 2) AS inventory_value
FROM cleaned
ORDER BY product_id;


-- Q10. Calculate selling price after discount.
-- Formula: price - (price * discount / 100).
WITH cleaned AS (
    SELECT
        product_id,
        CASE WHEN TRIM(raw_price) ~ '^[0-9]+([.][0-9]+)?$'
             THEN CAST(TRIM(raw_price) AS NUMERIC(10, 2)) END AS price,
        CASE WHEN TRIM(discount_percent) ~ '^[0-9]+([.][0-9]+)?$'
             THEN CAST(TRIM(discount_percent) AS NUMERIC(5, 2)) END AS discount
    FROM raw_products
)
SELECT
    product_id,
    price,
    discount,
    ROUND(price - (price * discount / 100.0), 2) AS selling_price
FROM cleaned
ORDER BY product_id;


-- Q11. Standardise product categories to lowercase and trim spaces.
SELECT
    product_id,
    category AS original_category,
    LOWER(TRIM(category)) AS clean_category
FROM raw_products
ORDER BY product_id;


-- Q12. Find the absolute difference between each valid price and 1,000.
SELECT
    product_id,
    CASE
        WHEN TRIM(raw_price) ~ '^[0-9]+([.][0-9]+)?$'
        THEN ROUND(ABS(CAST(TRIM(raw_price) AS NUMERIC(10, 2)) - 1000), 2)
        ELSE NULL
    END AS difference_from_1000
FROM raw_products
ORDER BY product_id;


-- Q13. Clean customer contact fields: email, city and phone.
SELECT
    customer_id,
    LOWER(TRIM(email)) AS clean_email,
    INITCAP(TRIM(city)) AS clean_city,
    REPLACE(REPLACE(TRIM(phone), ' ', ''), '-', '') AS clean_phone
FROM raw_customers
ORDER BY customer_id;


-- Q14. Create a readable product label; handle missing product names.
SELECT
    product_id,
    CONCAT(
        COALESCE(INITCAP(TRIM(product_name)), 'Unnamed product'),
        ' (',
        UPPER(REPLACE(REPLACE(TRIM(product_code), ' ', '-'), '_', '-')),
        ')'
    ) AS product_label
FROM raw_products
ORDER BY product_id;


-- PART 3: EXTRA PRACTICE EXAMPLES

-- Example 1. Count total products and products with valid prices.
SELECT
    COUNT(*) AS total_products,
    COUNT(CASE WHEN TRIM(raw_price) ~ '^[0-9]+([.][0-9]+)?$' THEN 1 END)
        AS valid_price_count
FROM raw_products;


-- Example 2. Format valid prices as text for display.
-- Do not use the formatted text for numeric calculations.
SELECT
    product_id,
    CASE
        WHEN TRIM(raw_price) ~ '^[0-9]+([.][0-9]+)?$'
        THEN CONCAT('INR ', CAST(CAST(TRIM(raw_price) AS NUMERIC(10, 2)) AS TEXT))
        ELSE 'Price unavailable'
    END AS display_price
FROM raw_products
ORDER BY product_id;


-- Example 3. Calculate estimated 5% tax on valid prices.
SELECT
    product_id,
    CASE
        WHEN TRIM(raw_price) ~ '^[0-9]+([.][0-9]+)?$'
        THEN ROUND(CAST(TRIM(raw_price) AS NUMERIC(10, 2)) * 0.05, 2)
        ELSE NULL
    END AS estimated_tax
FROM raw_products
ORDER BY product_id;


-- Example 4. Review rows that need manual correction.
SELECT product_id, product_name, raw_price, raw_stock, discount_percent
FROM raw_products
WHERE
    TRIM(raw_price) !~ '^[0-9]+([.][0-9]+)?$'
    OR TRIM(raw_stock) !~ '^[0-9]+$'
    OR TRIM(discount_percent) !~ '^[0-9]+([.][0-9]+)?$'
ORDER BY product_id;
