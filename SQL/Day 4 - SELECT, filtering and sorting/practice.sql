-- ============================================================
-- Day 04: SELECT, Filtering and Sorting
-- PART 1: SETUP

DROP TABLE IF EXISTS products;

CREATE TABLE products (
    product_id   INTEGER PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category     VARCHAR(50) NOT NULL,
    brand        VARCHAR(50),
    price        NUMERIC(10, 2) NOT NULL,
    stock        INTEGER NOT NULL DEFAULT 0,
    rating       NUMERIC(2, 1),
    discount     INTEGER NOT NULL DEFAULT 0,
    is_active    BOOLEAN NOT NULL DEFAULT TRUE
);

INSERT INTO products
    (product_id, product_name, category, brand, price, stock, rating, discount, is_active)
VALUES
    (1,  'Smartphone',    'Electronics', 'Samsung',  25000.00, 15, 4.5, 10, TRUE),
    (2,  'Laptop',        'Electronics', 'Dell',     55000.00,  8, 4.7,  5, TRUE),
    (3,  'Headphones',    'Electronics', 'Sony',      2500.00, 30, 4.2, 15, TRUE),
    (4,  'T-Shirt',       'Clothing',    'Nike',       799.00, 50, 4.0, 20, TRUE),
    (5,  'Jeans',         'Clothing',    'Levi''s',   1999.00, 25, 4.3, 10, TRUE),
    (6,  'Office Chair',  'Furniture',   'IKEA',       6500.00, 12, 4.1,  8, TRUE),
    (7,  'Dining Table',  'Furniture',   'IKEA',      15000.00,  5, NULL, 12, TRUE),
    (8,  'Smart Watch',   'Electronics', 'Samsung',   4500.00, 18, 4.4, 15, TRUE),
    (9,  'Running Shoes', 'Clothing',    'Adidas',    2999.00, 20, 4.6, 25, FALSE),
    (10, 'Coffee Maker',  'Appliances',  'Philips',   3500.00, 10, 3.9,  5, TRUE),
    (11, 'Water Bottle',  'Accessories', 'Milton',     499.00,100, 4.0,  0, TRUE),
    (12, 'Backpack',      'Accessories', 'Wildcraft', 1499.00,  0, NULL, 10, FALSE);

-- Verify setup: expected count = 12.
SELECT COUNT(*) AS total_products FROM products;


-- PART 2: PRACTICE QUESTIONS

-- Q1. Select specific columns.
SELECT product_name, category, brand, price
FROM products;

-- Q2. DISTINCT returns unique category values.
SELECT DISTINCT category
FROM products
ORDER BY category;

-- Q3. AS assigns column aliases.
SELECT
    product_name AS product,
    price AS selling_price
FROM products;

-- Q4. Comparison operator.
SELECT *
FROM products
WHERE price > 3000;

-- Q5. AND requires both conditions to be true.
SELECT *
FROM products
WHERE is_active = TRUE
  AND category = 'Electronics';

-- Q6. IN checks membership in a list of values.
SELECT *
FROM products
WHERE category IN ('Electronics', 'Clothing', 'Accessories');

-- Q7. BETWEEN includes both endpoints.
SELECT *
FROM products
WHERE price BETWEEN 1000 AND 10000;

-- Q8. ILIKE is PostgreSQL's case-insensitive pattern matching operator.
--     % matches any sequence of characters.
SELECT *
FROM products
WHERE product_name ILIKE '%phone%';

-- Q9. Use IS NULL, not = NULL.
SELECT *
FROM products
WHERE rating IS NULL;

-- Q10. Both conditions must be true.
SELECT *
FROM products
WHERE rating > 4
  AND stock > 10;

-- Q11. Parentheses apply the active condition to both alternatives.
SELECT *
FROM products
WHERE is_active = TRUE
  AND (
        (category = 'Electronics' AND price > 20000)
        OR
        (category = 'Clothing' AND price > 1500)
      );

-- Q12. ORDER BY sorts rows; LIMIT restricts the result count.
SELECT *
FROM products
WHERE is_active = TRUE
ORDER BY price DESC, product_name ASC
LIMIT 3;


-- PART 3: EXTRA PRACTICE EXAMPLES

-- A. Products with stock between 10 and 30, sorted by stock.
SELECT product_name, stock
FROM products
WHERE stock BETWEEN 10 AND 30
ORDER BY stock ASC;

-- B. Active products with a known rating, highest-rated first.
SELECT product_name, rating
FROM products
WHERE is_active = TRUE
  AND rating IS NOT NULL
ORDER BY rating DESC;

-- C. Second page when displaying 5 products per page.
SELECT product_id, product_name, price
FROM products
ORDER BY product_id
LIMIT 5 OFFSET 5;


