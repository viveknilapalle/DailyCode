-- =====================================================
-- DAILYCODE - SQL
-- DAY 03: INSERT, UPDATE, DELETE AND SAFE DATA CHANGES
-- Database: college_db
-- Tables: departments, students, courses, enrollments
-- SQL Dialect: PostgreSQL
-- =====================================================


-- =====================================================
-- 1. CREATE DATABASE
-- =====================================================

CREATE DATABASE college_db;

-- Connect to the database before executing the remaining
-- statements. In the PostgreSQL psql terminal, use:
-- \c college_db


-- =====================================================
-- 2. CREATE DEPARTMENTS TABLE
-- =====================================================

CREATE TABLE departments (
    department_id INT PRIMARY KEY,
    department_name VARCHAR(100) UNIQUE NOT NULL
);


-- =====================================================
-- 3. CREATE STUDENTS TABLE
-- =====================================================

CREATE TABLE students (
    student_id INT PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    department_id INT,

    CONSTRAINT fk_student_department
        FOREIGN KEY (department_id)
        REFERENCES departments(department_id)
);


-- =====================================================
-- 4. CREATE COURSES TABLE
-- =====================================================

CREATE TABLE courses (
    course_id INT PRIMARY KEY,
    course_name VARCHAR(100) NOT NULL,
    department_id INT NOT NULL,

    CONSTRAINT fk_course_department
        FOREIGN KEY (department_id)
        REFERENCES departments(department_id)
);


-- =====================================================
-- 5. CREATE ENROLLMENTS TABLE
-- =====================================================

CREATE TABLE enrollments (
    enrollment_id INT PRIMARY KEY,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    enrollment_date DATE NOT NULL,

    CONSTRAINT fk_enrollment_student
        FOREIGN KEY (student_id)
        REFERENCES students(student_id),

    CONSTRAINT fk_enrollment_course
        FOREIGN KEY (course_id)
        REFERENCES courses(course_id),

    CONSTRAINT unique_student_course
        UNIQUE (student_id, course_id)
);