-- Day 02: SQL DDL practice (PostgreSQL)
-- These are exercises, not a solution script. Complete each task yourself.
-- Use a separate practice schema/database so you do not overwrite your work.


/* EXERCISE 1 — Command families

   DDL: CREATE TABLE demo (id INTEGER);       -- defines database structure
   DML: INSERT INTO demo (id) VALUES (1);     -- inserts or changes table rows
   DQL: SELECT * FROM demo;                   -- retrieves rows
   DCL: GRANT SELECT ON demo TO analyst;      -- grants a permission (role must exist)
   TCL: BEGIN; UPDATE demo SET id = 2; COMMIT; -- controls a transaction

   Other examples:
   DDL: ALTER TABLE, DROP TABLE
   DML: UPDATE, DELETE
   DCL: REVOKE
   TCL: ROLLBACK, SAVEPOINT
*/


/* EXERCISE 2 — Database and schema

   Run while connected to a different database (for example, postgres):
*/
CREATE DATABASE training_shop;

/*
   In psql, connect with:
   \connect training_shop

   In pgAdmin or another GUI, open a connection/query window for training_shop.
   Then run:
*/
CREATE SCHEMA inventory;

/*
   PostgreSQL:
   - A database is a top-level container.
   - A schema is a namespace inside that database; one database can contain
     multiple schemas.
   - Connect to the database first, then use schema-qualified names such as
     inventory.customers.

   MySQL:
   - CREATE SCHEMA is effectively a synonym for CREATE DATABASE.
   - USE training_shop selects the database for subsequent statements.
*/


/* EXERCISE 3 — Customers table */

CREATE TABLE inventory.customers (
    customer_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    first_name  VARCHAR(80) NOT NULL,
    last_name   VARCHAR(80) NOT NULL,
    email       VARCHAR(255) NOT NULL UNIQUE,
    phone       VARCHAR(25) UNIQUE,
    birth_date  DATE,
    created_at  TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    is_active   BOOLEAN NOT NULL DEFAULT TRUE
);


/* EXERCISE 4 — Products table */

CREATE TABLE inventory.products (
    product_id    BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    sku           VARCHAR(40) NOT NULL UNIQUE,
    product_name  VARCHAR(150) NOT NULL,
    description   TEXT,
    price         NUMERIC(10, 2) NOT NULL CHECK (price >= 0),
    stock_quantity INTEGER NOT NULL DEFAULT 0 CHECK (stock_quantity >= 0),
    is_available  BOOLEAN NOT NULL DEFAULT TRUE
);


/* EXERCISE 5 — Orders and order_items */

CREATE TABLE inventory.orders (
    order_id    BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_id BIGINT NOT NULL,
    order_date  TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    status      VARCHAR(20) NOT NULL DEFAULT 'pending'
                CHECK (status IN
                    ('pending', 'paid', 'shipped', 'delivered', 'cancelled')),
    CONSTRAINT fk_orders_customer
        FOREIGN KEY (customer_id)
        REFERENCES inventory.customers (customer_id)
);

CREATE TABLE inventory.order_items (
    order_id   BIGINT NOT NULL,
    product_id BIGINT NOT NULL,
    quantity   INTEGER NOT NULL CHECK (quantity > 0),
    unit_price NUMERIC(10, 2) NOT NULL CHECK (unit_price >= 0),
    CONSTRAINT pk_order_items PRIMARY KEY (order_id, product_id),
    CONSTRAINT fk_order_items_order
        FOREIGN KEY (order_id)
        REFERENCES inventory.orders (order_id),
    CONSTRAINT fk_order_items_product
        FOREIGN KEY (product_id)
        REFERENCES inventory.products (product_id)
);


/* EXERCISE 6 — ALTER

   1. Add an optional address column to customers.
*/
ALTER TABLE inventory.customers
ADD COLUMN address TEXT;

/*
   2. Add a required currency_code column to products with a suitable default.
   The default allows existing rows to receive a value when the column is added.
*/
ALTER TABLE inventory.products
ADD COLUMN currency_code CHAR(3) NOT NULL DEFAULT 'INR';

/* 3. Rename a column. */
ALTER TABLE inventory.products
RENAME COLUMN is_available TO is_active;

/* 4. Change a column type using PostgreSQL syntax. */
ALTER TABLE inventory.customers
ALTER COLUMN phone TYPE VARCHAR(30);

/* 5. Remove a default from a column. */
ALTER TABLE inventory.products
ALTER COLUMN currency_code DROP DEFAULT;


/* EXERCISE 7 — Constraint reasoning

   The following test statements are intentionally commented out so the full
   answer file can run without stopping on expected constraint errors.
   Execute each test separately after inserting the valid sample records below.
*/

/* Valid sample data for testing the constraints. */
INSERT INTO inventory.customers
    (first_name, last_name, email, phone)
VALUES
    ('Asha', 'Patil', 'asha@example.com', '9000000001'),
    ('Ravi', 'Shah', 'ravi@example.com', '9000000002');

INSERT INTO inventory.products
    (sku, product_name, description, price, stock_quantity)
VALUES
    ('SKU-100', 'Keyboard', 'Wired keyboard', 799.00, 25),
    ('SKU-200', 'Mouse', 'Wireless mouse', 499.00, 40);

INSERT INTO inventory.orders (customer_id, shipping_address)
VALUES (1, 'Pune, Maharashtra');

INSERT INTO inventory.order_items (order_id, product_id, quantity, unit_price)
VALUES (1, 1, 2, 799.00);

/*
   1. Duplicate customer email — FAILS because email has a UNIQUE constraint.
   INSERT INTO inventory.customers (first_name, last_name, email)
   VALUES ('Duplicate', 'Person', 'asha@example.com');

   2. Customer without first_name — FAILS because first_name is NOT NULL.
   INSERT INTO inventory.customers (last_name, email)
   VALUES ('MissingFirstName', 'missing@example.com');

   3. Product with a negative price — FAILS because CHECK (price >= 0).
   INSERT INTO inventory.products (sku, product_name, price)
   VALUES ('SKU-NEG', 'Invalid product', -10.00);

   4. Order with a customer_id that does not exist — FAILS because of the FK.
   INSERT INTO inventory.orders (customer_id, shipping_address)
   VALUES (999999, 'Unknown address');

   5. Order item with quantity zero — FAILS because CHECK (quantity > 0).
   INSERT INTO inventory.order_items (order_id, product_id, quantity, unit_price)
   VALUES (1, 2, 0, 499.00);

   6. Order item with a product_id that does not exist — FAILS because of the FK.
   INSERT INTO inventory.order_items (order_id, product_id, quantity, unit_price)
   VALUES (1, 999999, 1, 100.00);

   7. Duplicate order_id/product_id pair — FAILS because the pair is the
      composite primary key. The sample data already contains (1, 1).
   INSERT INTO inventory.order_items (order_id, product_id, quantity, unit_price)
   VALUES (1, 1, 3, 799.00);

   8. Product while omitting stock_quantity — SUCCEEDS; DEFAULT 0 is applied.
   INSERT INTO inventory.products (sku, product_name, price)
   VALUES ('SKU-300', 'USB Cable', 199.00);

   9. Explicit NULL in nullable description — SUCCEEDS; description permits NULL.
   INSERT INTO inventory.products (sku, product_name, description, price)
   VALUES ('SKU-400', 'Desk Mat', NULL, 299.00);

   10. Explicit NULL in a NOT NULL column — FAILS.
   INSERT INTO inventory.products (sku, product_name, price)
   VALUES ('SKU-500', NULL, 100.00);

   Note: PostgreSQL generates identity values automatically for omitted IDs.
   If you run the valid sample inserts more than once, the unique email/SKU
   constraints will reject duplicates. Use fresh values or reset the practice
   schema before repeating the tests.
*/


/* EXERCISE 8 — DROP and safe cleanup

   1. Dropping customers first may fail because orders.customer_id references
      customers.customer_id through a foreign key. The referenced parent table
      is protected while dependent rows/tables exist.

   2. Drop child tables before parent tables:
*/
DROP TABLE IF EXISTS inventory.order_items;
DROP TABLE IF EXISTS inventory.orders;
DROP TABLE IF EXISTS inventory.products;
DROP TABLE IF EXISTS inventory.customers;

/*
   3. DROP TABLE removes the table definition and its data.
      DELETE FROM removes rows from a table but leaves the table structure,
      columns and constraints in place.

   Example:
   DELETE FROM inventory.customers WHERE customer_id = 10;
   DROP TABLE inventory.customers;
*/


/* EXERCISE 9 — MySQL translation

   PostgreSQL identity:
   customer_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY

   MySQL equivalent:
   customer_id BIGINT AUTO_INCREMENT PRIMARY KEY

   PostgreSQL boolean:
   is_active BOOLEAN NOT NULL DEFAULT TRUE

   MySQL equivalent (BOOLEAN is an alias for TINYINT(1)):
   is_active BOOLEAN NOT NULL DEFAULT TRUE
   -- You may also write TINYINT(1) NOT NULL DEFAULT 1.

   PostgreSQL timestamp with time zone:
   created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP

   MySQL equivalent:
   created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
   -- MySQL TIMESTAMP performs session-time-zone conversion; it is not identical
   -- to PostgreSQL TIMESTAMPTZ in all semantics.

   PostgreSQL type change:
   ALTER TABLE inventory.customers
   ALTER COLUMN phone TYPE VARCHAR(30);

   MySQL equivalent:
   ALTER TABLE customers
   MODIFY COLUMN phone VARCHAR(30);
   -- MySQL MODIFY COLUMN generally requires restating the full column definition
   -- if existing attributes such as NOT NULL or DEFAULT must be preserved.
*/


/* EXERCISE 10 — Design challenge

   A product may optionally belong to a category in this design. Therefore,
   category_id is nullable: products can exist before being categorized.
   Each category name is required and unique.
*/

CREATE TABLE inventory.categories (
    category_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    category_name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    is_active BOOLEAN NOT NULL DEFAULT TRUE
);

/* Add the optional category relationship to products. */
ALTER TABLE inventory.products
ADD COLUMN category_id BIGINT;

ALTER TABLE inventory.products
ADD CONSTRAINT fk_products_category
FOREIGN KEY (category_id)
REFERENCES inventory.categories (category_id);

/*
   Example category and product assignment:
*/
INSERT INTO inventory.categories (category_name, description)
VALUES ('Accessories', 'Computer and electronic accessories');

UPDATE inventory.products
SET category_id = 1
WHERE sku = 'SKU-100';

/*
   Because category_id is nullable, a product can have no category.
   If every product must belong to a category, define category_id as NOT NULL.
   For an existing populated table, first populate valid category IDs and only
   then apply:
*/
-- ALTER TABLE inventory.products
-- ALTER COLUMN category_id SET NOT NULL;

/* End of Day 02 answer key. */
