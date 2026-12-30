-- ============================================================
-- Day 05: NULL Semantics and Conditional Expressions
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
    (12, 'Backpack',      'Accessories', NULL,        1499.00,  0, NULL, 10, FALSE);

-- Verify setup: expected count = 12.
SELECT COUNT(*) AS total_products FROM products;


-- PART 2: PRACTICE QUESTIONS AND SOLUTIONS

-- Q1. Display product_name and rating for products whose rating is NULL.
SELECT product_name, rating
FROM products
WHERE rating IS NULL;

-- Q2. Display product_name and rating for products whose rating is NOT NULL.
SELECT product_name, rating
FROM products
WHERE rating IS NOT NULL;

-- Q3. Display product_name and rating. Show 'Not rated' whenever
--     rating is NULL. Use COALESCE.
SELECT
    product_name,
    COALESCE(rating::TEXT, 'Not rated') AS rating_display
FROM products;

-- Q4. Display product_name, brand, and a brand label that shows
--     'Brand not provided' when brand is NULL.
SELECT
    product_name,
    brand,
    COALESCE(brand, 'Brand not provided') AS brand_display
FROM products;

-- Q5. Display product_name and rating_status using CASE:
--     NULL rating       -> Not rated
--     rating >= 4.5     -> Excellent
--     rating >= 4.0     -> Good
--     otherwise         -> Needs improvement
SELECT
    product_name,
    rating,
    CASE
        WHEN rating IS NULL THEN 'Not rated'
        WHEN rating >= 4.5 THEN 'Excellent'
        WHEN rating >= 4.0 THEN 'Good'
        ELSE 'Needs improvement'
    END AS rating_status
FROM products;

-- Q6. Display product_name, stock, and stock_status using CASE:
--     stock = 0         -> Out of stock
--     stock between 1 and 10 -> Low stock
--     otherwise         -> Available
SELECT
    product_name,
    stock,
    CASE
        WHEN stock = 0 THEN 'Out of stock'
        WHEN stock BETWEEN 1 AND 10 THEN 'Low stock'
        ELSE 'Available'
    END AS stock_status
FROM products;

-- Q7. Display product_name and price_segment using CASE:
--     price >= 20000 -> Premium
--     price >= 5000  -> Mid-range
--     otherwise      -> Budget
SELECT
    product_name,
    price,
    CASE
        WHEN price >= 20000 THEN 'Premium'
        WHEN price >= 5000 THEN 'Mid-range'
        ELSE 'Budget'
    END AS price_segment
FROM products;

-- Q8. Show the total number of products, number of products with
--     a known rating, and average rating.
SELECT
    COUNT(*) AS total_products,
    COUNT(rating) AS products_with_rating,
    AVG(rating) AS average_rating
FROM products;

-- Q9. Display products where rating is 4 or below, including products
--     whose rating is NULL.
SELECT product_name, rating
FROM products
WHERE rating <= 4
   OR rating IS NULL;

-- Q10. Use NULLIF to return NULL when the input value is zero.
--      Demonstrate it with the values 0 and 5.
SELECT
    NULLIF(0, 0) AS zero_becomes_null,
    NULLIF(5, 0) AS five_remains_five;

-- Q11. Display product_name and category_group using a simple CASE:
--      Electronics -> Tech
--      Clothing    -> Apparel
--      Other categories -> Other
SELECT
    product_name,
    category,
    CASE category
        WHEN 'Electronics' THEN 'Tech'
        WHEN 'Clothing' THEN 'Apparel'
        ELSE 'Other'
    END AS category_group
FROM products;

-- Q12. Use IS DISTINCT FROM to find products whose rating is distinct
--      from 4.0, treating NULL as a distinct value.
SELECT product_name, rating
FROM products
WHERE rating IS DISTINCT FROM 4.0;


-- PART 3: EXTRA PRACTICE EXAMPLES

-- A. Compare total products with products that have a known brand.
SELECT
    COUNT(*) AS total_products,
    COUNT(brand) AS products_with_brand
FROM products;

-- B. Display a fallback rating of 0 for products with NULL ratings.
--    This changes only the query output, not stored data.
SELECT
    product_name,
    COALESCE(rating, 0.0) AS displayed_rating
FROM products
ORDER BY product_name;

-- C. Categorize ratings while keeping missing ratings explicit.
SELECT
    product_name,
    CASE
        WHEN rating IS NULL THEN 'Missing'
        WHEN rating >= 4.5 THEN 'High'
        WHEN rating >= 4.0 THEN 'Moderate'
        ELSE 'Low'
    END AS rating_band
FROM products
ORDER BY product_name;


