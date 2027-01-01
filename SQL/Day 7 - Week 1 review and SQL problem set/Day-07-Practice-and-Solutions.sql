-- DAY 07: WEEK 1 REVIEW — 15 MIXED SQL QUESTIONS AND SOLUTIONS
-- Primary dialect: PostgreSQL
-- ============================================================
-- PART 1: SETUP — PRODUCTS TABLE
-- ============================================================

DROP TABLE IF EXISTS products;

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(50),
    brand VARCHAR(50),
    price NUMERIC(10, 2) NOT NULL,
    stock INTEGER NOT NULL,
    rating NUMERIC(2, 1),
    discount_percent NUMERIC(5, 2) DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE
);

INSERT INTO products
    (product_id, product_name, category, brand, price, stock,
     rating, discount_percent, is_active)
VALUES
    (1,  'Smartphone',   'Electronics', 'Samsung',   25000, 15, 4.5, 10, TRUE),
    (2,  'Laptop',       'Electronics', 'Dell',      55000,  8, 4.7,  5, TRUE),
    (3,  'Headphones',   'Electronics', 'Sony',       2500, 30, 4.2, 15, TRUE),
    (4,  'T-Shirt',      'Clothing',    'Nike',        799, 50, 4.0, 20, TRUE),
    (5,  'Jeans',        'Clothing',    'Levi''s',    1999, 25, 4.3, 10, TRUE),
    (6,  'Office Chair', 'Furniture',   'IKEA',       6500, 12, 4.1,  8, TRUE),
    (7,  'Dining Table', 'Furniture',   'IKEA',      15000,  5, NULL, 12, TRUE),
    (8,  'Smart Watch',  'Electronics', 'Samsung',    4500, 18, 4.4, 15, TRUE),
    (9,  'Running Shoes','Clothing',    'Adidas',     2999, 20, 4.6, 25, FALSE),
    (10, 'Coffee Maker', 'Appliances',  'Philips',    3500, 10, 3.9,  5, TRUE),
    (11, 'Water Bottle','Accessories',  'Milton',      499,100, 4.0,  0, TRUE),
    (12, 'Backpack',     'Accessories', 'Wildcraft',  1499,  0, NULL, 10, FALSE);

-- Verify setup
SELECT COUNT(*) AS product_count FROM products;
SELECT * FROM products ORDER BY product_id;


-- ============================================================
-- PART 2: PRACTICE QUESTIONS AND SOLUTION QUERIES
-- ============================================================


-- ------------------------------------------------------------
-- Q1. Recreate the college schema with departments, students,
--     courses and enrollments. Add the required PK, FK,
--     NOT NULL and UNIQUE constraints.
-- ------------------------------------------------------------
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


-- ------------------------------------------------------------
-- Q2. Add phone_number to students, then rename it to phone.
-- ------------------------------------------------------------
ALTER TABLE students
ADD COLUMN phone_number VARCHAR(20);

ALTER TABLE students
RENAME COLUMN phone_number TO phone;


-- ------------------------------------------------------------
-- Q3. Insert at least two departments, three students and
--     three courses. Add enrolment records. Parent rows must
--     exist before their dependent rows.
-- ------------------------------------------------------------
INSERT INTO departments (department_id, department_name)
VALUES
    (1, 'Computer Science'),
    (2, 'Information Technology');

INSERT INTO students (student_id, student_name, email, department_id, phone)
VALUES
    (101, 'Aarav Shah', 'aarav@example.com', 1, '9876543210'),
    (102, 'Diya Patil', 'diya@example.com', 1, '9876501234'),
    (103, 'Kabir Joshi', 'kabir@example.com', 2, '9822012345');

INSERT INTO courses (course_id, course_name, department_id)
VALUES
    (201, 'Database Management Systems', 1),
    (202, 'Data Structures', 1),
    (203, 'Computer Networks', 2);

INSERT INTO enrollments
    (enrollment_id, student_id, course_id, enrollment_date)
VALUES
    (301, 101, 201, DATE '2026-07-10'),
    (302, 101, 202, DATE '2026-07-11'),
    (303, 102, 201, DATE '2026-07-10'),
    (304, 103, 203, DATE '2026-07-12');

-- Verify the inserted college records
SELECT * FROM departments ORDER BY department_id;
SELECT * FROM students ORDER BY student_id;
SELECT * FROM courses ORDER BY course_id;
SELECT * FROM enrollments ORDER BY enrollment_id;


-- ------------------------------------------------------------
-- Q4. Insert a new product with all required fields, then
--     retrieve the inserted row.
-- ------------------------------------------------------------
INSERT INTO products
    (product_id, product_name, category, brand, price, stock,
     rating, discount_percent, is_active)
VALUES
    (13, 'Wireless Mouse', 'Electronics', 'Logitech',
     1299.00, 25, 4.4, 10, TRUE);

SELECT *
FROM products
WHERE product_id = 13;


-- ------------------------------------------------------------
-- Q5. Increase the price of active Electronics products by 5%.
--     Preview affected rows, update inside a transaction,
--     inspect the result, then commit.
-- ------------------------------------------------------------
SELECT *
FROM products
WHERE category = 'Electronics'
  AND is_active = TRUE;

BEGIN;

UPDATE products
SET price = ROUND(price * 1.05, 2)
WHERE category = 'Electronics'
  AND is_active = TRUE;

SELECT *
FROM products
WHERE category = 'Electronics'
  AND is_active = TRUE;

COMMIT;


-- ------------------------------------------------------------
-- Q6. Delete products that are inactive and have zero stock.
--     Preview the rows before deleting.
-- ------------------------------------------------------------
SELECT *
FROM products
WHERE is_active = FALSE
  AND stock = 0;

DELETE FROM products
WHERE is_active = FALSE
  AND stock = 0
RETURNING *;


-- ------------------------------------------------------------
-- Q7. Display product name, category, brand and price for
--     products costing more than 1,000. Sort high to low.
-- ------------------------------------------------------------
SELECT product_name, category, brand, price
FROM products
WHERE price > 1000
ORDER BY price DESC;


-- ------------------------------------------------------------
-- Q8. Find active products in Electronics, Clothing or
--     Accessories using IN.
-- ------------------------------------------------------------
SELECT *
FROM products
WHERE is_active = TRUE
  AND category IN ('Electronics', 'Clothing', 'Accessories')
ORDER BY category, product_name;


-- ------------------------------------------------------------
-- Q9. Find products priced between 500 and 3,000 inclusive,
--     with stock greater than 10. Sort by rating descending.
-- ------------------------------------------------------------
SELECT *
FROM products
WHERE price BETWEEN 500 AND 3000
  AND stock > 10
ORDER BY rating DESC NULLS LAST;


-- ------------------------------------------------------------
-- Q10. Find product names containing 'phone', case-insensitive
--      in PostgreSQL.
-- ------------------------------------------------------------
SELECT *
FROM products
WHERE product_name ILIKE '%phone%';


-- ------------------------------------------------------------
-- Q11. Find products with missing ratings, then products
--      with known ratings.
-- ------------------------------------------------------------
-- Missing ratings
SELECT *
FROM products
WHERE rating IS NULL;

-- Known ratings
SELECT *
FROM products
WHERE rating IS NOT NULL;


-- ------------------------------------------------------------
-- Q12. Display rating, replacing NULL with 'Not rated'.
--      Convert rating to text so both CASE branches have
--      compatible output types.
-- ------------------------------------------------------------
SELECT
    product_id,
    product_name,
    COALESCE(CAST(rating AS TEXT), 'Not rated') AS rating_display
FROM products
ORDER BY product_id;


-- ------------------------------------------------------------
-- Q13. Display product name, price, discount and calculated
--      selling price rounded to two decimal places.
-- ------------------------------------------------------------
SELECT
    product_name,
    price,
    discount_percent,
    ROUND(price - (price * discount_percent / 100.0), 2)
        AS selling_price
FROM products
ORDER BY product_id;


-- ------------------------------------------------------------
-- Q14. Display a standardised product code by trimming outer
--      spaces and converting it to uppercase. Also display
--      brand in uppercase, using a fallback for NULL brands.
--      (The products sample has no NULL brand, but the
--       COALESCE expression handles one if present.)
-- ------------------------------------------------------------
SELECT
    product_id,
    UPPER(TRIM(product_name)) AS standardised_product_name,
    UPPER(COALESCE(TRIM(brand), 'BRAND NOT PROVIDED')) AS standardised_brand
FROM products
ORDER BY product_id;


-- ------------------------------------------------------------
-- Q15. Find products rated above 4.0 OR with no rating,
--      and with stock greater than 10. Parentheses make
--      the intended OR condition explicit.
-- ------------------------------------------------------------
SELECT *
FROM products
WHERE (rating > 4.0 OR rating IS NULL)
  AND stock > 10
ORDER BY product_name;


