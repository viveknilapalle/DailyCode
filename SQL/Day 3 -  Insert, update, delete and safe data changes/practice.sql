-- DAY 03: INSERT, UPDATE, DELETE AND SAFE DATA CHANGES
-- Database: college_db
-- SQL Dialect: PostgreSQL
--
-- Run after completing Day 1 setup.sql and connecting to college_db. Execute sections in order.
-- =====================================================

-- =====================================================
-- A. INSERT PRACTICE
-- =====================================================

-- 1. Insert a new department.
INSERT INTO departments (department_id, department_name)
VALUES (6, 'Cyber Security');

-- 2. Insert three students in one statement.
INSERT INTO students (student_id, student_name, email, department_id)
VALUES
    (109, 'Ankit Verma', 'ankit@example.com', 6),
    (110, 'Riya Sharma', 'riya@example.com', 6),
    (111, 'Arjun Mehta', 'arjun@example.com', 1);

-- 3. Insert a new course.
INSERT INTO courses (course_id, course_name, department_id)
VALUES (209, 'Cyber Security Fundamentals', 6);

-- 4. Insert multiple enrollments.
INSERT INTO enrollments (enrollment_id, student_id, course_id, enrollment_date)
VALUES
    (13, 101, 209, DATE '2026-02-01'),
    (14, 102, 209, DATE '2026-02-02'),
    (15, 103, 203, DATE '2026-02-03');

-- 5. Create a backup table and copy department 1 students.
-- This is a snapshot, not a continuously synchronized table.
CREATE TABLE students_backup (
    student_id INT,
    student_name VARCHAR(100),
    email VARCHAR(150),
    department_id INT
);

INSERT INTO students_backup (student_id, student_name, email, department_id)
SELECT student_id, student_name, email, department_id
FROM students
WHERE department_id = 1;

SELECT * FROM students_backup;


-- =====================================================
-- B. UPDATE PRACTICE
-- =====================================================

-- 6. Change the email of student 102.
UPDATE students
SET email = 'priya.patel@example.com'
WHERE student_id = 102;

-- 7. Update the names of two students.
UPDATE students
SET student_name = CASE
    WHEN student_id = 103 THEN 'Rahul Kumar'
    WHEN student_id = 104 THEN 'Sneha Sharma'
END
WHERE student_id IN (103, 104);

-- 8. Change the department of student 105.
UPDATE students
SET department_id = 6
WHERE student_id = 105;

-- 9. Update multiple columns of student 101.
UPDATE students
SET
    student_name = 'Amit Sharma Updated',
    email = 'amit.updated@example.com'
WHERE student_id = 101;

-- 10. Update students currently belonging to department 5.
UPDATE students
SET department_id = 6
WHERE department_id = 5;


-- =====================================================
-- C. DELETE PRACTICE
-- =====================================================

-- 11. Delete the three students inserted in Question 2.
DELETE FROM students
WHERE student_id IN (109, 110, 111);

-- 12. Inspect and delete enrollment 13.
SELECT * FROM enrollments WHERE enrollment_id = 13;

DELETE FROM enrollments
WHERE enrollment_id = 13;

-- 13. Insert, inspect and delete only the test students.
INSERT INTO students (student_id, student_name, email, department_id)
VALUES
    (113, 'Test Student 1', 'test1@example.com', 6),
    (114, 'Test Student 2', 'test2@example.com', 6);

SELECT student_id, student_name, department_id
FROM students
WHERE department_id = 6
  AND student_id IN (113, 114);

DELETE FROM students
WHERE department_id = 6
  AND student_id IN (113, 114);

SELECT * FROM students
WHERE student_id IN (113, 114);

-- 14. Demonstrate DELETE versus TRUNCATE using a separate table.
CREATE TABLE test_records (
    record_id INT PRIMARY KEY,
    record_name VARCHAR(100)
);

INSERT INTO test_records (record_id, record_name)
VALUES
    (1, 'Record A'),
    (2, 'Record B'),
    (3, 'Record C');

-- DELETE removes only the selected row.
DELETE FROM test_records
WHERE record_id = 1;

SELECT * FROM test_records;

-- TRUNCATE removes all remaining rows but preserves the table.
TRUNCATE TABLE test_records;

SELECT * FROM test_records;

-- The table still exists and can accept new rows.
INSERT INTO test_records (record_id, record_name)
VALUES (4, 'Record D');

SELECT * FROM test_records;


-- =====================================================
-- D. RETURNING PRACTICE (POSTGRESQL)
-- =====================================================

-- 15. Insert a student and return the inserted record.
INSERT INTO students (student_id, student_name, email, department_id)
VALUES (112, 'Kunal Joshi', 'kunal@example.com', 1)
RETURNING *;

-- 16. Update the email and return the updated record.
UPDATE students
SET email = 'kunal.joshi@example.com'
WHERE student_id = 112
RETURNING *;

-- 17. Insert a test enrollment, then delete and return it.
INSERT INTO enrollments (enrollment_id, student_id, course_id, enrollment_date)
VALUES (16, 112, 201, DATE '2026-02-10');

DELETE FROM enrollments
WHERE enrollment_id = 16
RETURNING *;


-- =====================================================
-- E. TRANSACTION PRACTICE
-- =====================================================

-- 18. Update an email, roll back, and verify the original value.
SELECT student_id, email
FROM students
WHERE student_id = 102;

BEGIN;

UPDATE students
SET email = 'temporary@example.com'
WHERE student_id = 102
RETURNING *;

ROLLBACK;

SELECT student_id, email
FROM students
WHERE student_id = 102;

-- 19. Insert a test enrollment, delete it in a transaction,
-- inspect the result, and commit the deletion.
-- Student 101 is not already enrolled in course 208.
INSERT INTO enrollments (enrollment_id, student_id, course_id, enrollment_date)
VALUES (17, 101, 208, DATE '2026-02-15');

BEGIN;

DELETE FROM enrollments
WHERE enrollment_id = 17
RETURNING *;

-- This returns no rows because the deletion is visible
-- within the current transaction.
SELECT *
FROM enrollments
WHERE enrollment_id = 17;

COMMIT;

-- Confirm that the deletion was committed.
SELECT *
FROM enrollments
WHERE enrollment_id = 17;

-- 20. Use a SAVEPOINT to roll back only the second update.
BEGIN;

-- First update.
UPDATE students
SET email = 'first.update@example.com'
WHERE student_id = 102;

SAVEPOINT first_update_completed;

-- Second update.
UPDATE students
SET email = 'second.update@example.com'
WHERE student_id = 103;

-- Undo the second update only.
ROLLBACK TO SAVEPOINT first_update_completed;

-- Save the first update.
COMMIT;

SELECT student_id, email
FROM students
WHERE student_id IN (102, 103);


-- =====================================================
-- FINAL VERIFICATION
-- =====================================================

SELECT * FROM departments;
SELECT * FROM students;
SELECT * FROM courses;
SELECT * FROM enrollments;
SELECT * FROM students_backup;
SELECT * FROM test_records;

SELECT COUNT(*) AS total_students FROM students;
SELECT COUNT(*) AS total_enrollments FROM enrollments;

