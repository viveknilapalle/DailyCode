
-- Day 01: Database and Relational Model

-- Create the database separately if needed:
-- CREATE DATABASE college_db;

-- Connect to college_db before running the following commands.

CREATE TABLE departments (
    department_id INT PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE students (
    student_id INT PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE,
    department_id INT,
    FOREIGN KEY (department_id)
        REFERENCES departments(department_id)
);

CREATE TABLE courses (
    course_id INT PRIMARY KEY,
    course_name VARCHAR(100) NOT NULL,
    department_id INT NOT NULL,
    FOREIGN KEY (department_id)
        REFERENCES departments(department_id)
);

CREATE TABLE enrollments (
    enrollment_id INT PRIMARY KEY,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    enrollment_date DATE,
    FOREIGN KEY (student_id)
        REFERENCES students(student_id),
    FOREIGN KEY (course_id)
        REFERENCES courses(course_id),
    UNIQUE (student_id, course_id)
);

-- Insert sample data

INSERT INTO departments VALUES
(1, 'Computer Science'),
(2, 'Mechanical');

INSERT INTO students VALUES
(101, 'Vivek', 'vivek@example.com', 1),
(102, 'Rahul', 'rahul@example.com', 2);

INSERT INTO courses VALUES
(201, 'Database Management', 1),
(202, 'Machine Learning', 1),
(203, 'Thermodynamics', 2);

INSERT INTO enrollments VALUES
(1, 101, 201, '2026-12-26'),
(2, 101, 202, '2026-12-26'),
(3, 102, 203, '2026-12-26');

-- Inspect the tables

SELECT * FROM departments;
SELECT * FROM students;
SELECT * FROM courses;
SELECT * FROM enrollments;
