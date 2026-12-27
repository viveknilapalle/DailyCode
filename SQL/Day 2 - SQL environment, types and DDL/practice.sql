-- Day 02: SQL DDL practice (PostgreSQL)
-- These are exercises, not a solution script. Complete each task yourself.
-- Use a separate practice schema/database so you do not overwrite your work.

-- EXERCISE 1 — Command families
-- 1. Write one example command for each: DDL, DML, DQL, DCL and TCL.
-- 2. In a comment, explain the purpose of each command.

-- EXERCISE 2 — Database and schema
-- 1. Create a database named training_shop using your SQL client or psql.
-- 2. Connect to it.
-- 3. Create a schema named inventory.
-- 4. Explain how this differs from MySQL's CREATE DATABASE / USE workflow.

-- EXERCISE 3 — Customers table
-- Create inventory.customers with:
-- - customer_id: generated identity primary key
-- - first_name and last_name: required text fields
-- - email: required and unique
-- - phone: optional and unique
-- - birth_date: optional date
-- - created_at: required timestamp with time zone, default current timestamp
-- - is_active: required boolean, default TRUE

-- EXERCISE 4 — Products table
-- Create inventory.products with:
-- - product_id: generated identity primary key
-- - sku: required and unique
-- - product_name: required text
-- - description: optional long text
-- - price: required NUMERIC with two decimal places; cannot be negative
-- - stock_quantity: required integer, default 0; cannot be negative
-- - is_available: required boolean, default TRUE

-- EXERCISE 5 — Orders and order_items
-- Create inventory.orders with:
-- - order_id: generated identity primary key
-- - customer_id: required foreign key to customers
-- - order_date: timestamp with time zone, default current timestamp
-- - status: required, default 'pending'; only allow pending, paid, shipped,
--   delivered or cancelled
--
-- Create inventory.order_items with:
-- - order_id: required foreign key to orders
-- - product_id: required foreign key to products
-- - quantity: required integer greater than zero
-- - unit_price: required exact decimal amount, zero or greater
-- - a composite primary key on (order_id, product_id)

-- EXERCISE 6 — ALTER
-- 1. Add an optional address column to customers.
-- 2. Add a required currency_code column to products with a suitable default.
-- 3. Rename a column of your choice.
-- 4. Change the type of a column using PostgreSQL syntax.
-- 5. Remove a default from a column.

-- EXERCISE 7 — Constraint reasoning
-- For each attempted operation, predict whether it should succeed or fail,
-- then test it. Explain the reason in a SQL comment.
-- 1. Insert two customers with the same email.
-- 2. Insert a customer without first_name.
-- 3. Insert a product with a negative price.
-- 4. Insert an order using a customer_id that does not exist.
-- 5. Insert an order item with quantity 0.
-- 6. Insert an order item with a product_id that does not exist.
-- 7. Insert two order_items with the same order_id and product_id.
-- 8. Insert a product while omitting stock_quantity.
-- 9. Insert NULL explicitly into a nullable description column.
-- 10. Insert NULL into a NOT NULL column.

-- EXERCISE 8 — DROP and safe cleanup
-- 1. Explain why dropping customers before orders may fail.
-- 2. Write statements to remove your practice tables in a safe dependency order.
-- 3. Explain the difference between DROP TABLE and DELETE FROM.

-- EXERCISE 9 — MySQL translation
-- Rewrite the identity column, boolean column, timestamp column and ALTER
-- TYPE statement from your PostgreSQL work using MySQL syntax.

-- EXERCISE 10 — Design challenge
-- Design a categories table and connect products to categories with a foreign key.
-- Decide whether a product must have a category or whether the category can be NULL.
-- Add appropriate primary key, unique, not-null and default constraints.
