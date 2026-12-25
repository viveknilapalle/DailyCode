# SQL --- Consolidated, Job-Oriented Learning Roadmap


------------------------------------------------------------------------

## 1.  use this roadmap for 

- SQL foundations
- analytical querying
- relational database design 
- data preparation
- reporting 
- practical database workflows

## 2. Learning roadmap at a glance

  -----------------------------------------------------------------------
  Days                                Learning area
  ----------------------------------- -----------------------------------
  1--4                                Database foundations, relational
                                      model, SQL syntax, data types,
                                      operators, DDL, DML and constraints

  5--7                                SELECT query structure, filtering,
                                      sorting, conditional logic,
                                      aggregation and grouping

  8--10                               JOINs, multi-table relationships,
                                      set operations and relational query
                                      patterns

  11--13                              NULL handling, data cleaning,
                                      string, numeric, date/time and
                                      conversion functions

  14--16                              Subqueries, correlated queries,
                                      CTEs, recursive queries and
                                      advanced query composition

  17--19                              Window functions, ranking,
                                      analytical calculations and
                                      business analysis patterns

  20--21                              Views, reporting queries, KPI
                                      datasets and pivot/unpivot concepts

  22--24                              Database design, normalisation,
                                      dimensional modelling, integrity,
                                      transactions and isolation

  25--28                              Indexes, query analysis,
                                      optimisation, stored procedures,
                                      functions, dynamic SQL and security

  29--32                              Database platforms, SQL with
                                      Python, ETL/ELT, backup, restore
                                      and schema workflows

  33--35                              End-to-end project, testing,
                                      optimisation, documentation and
                                      interview preparation
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 3. Detailed day-wise roadmap

## Week 1 --- Database and SQL Foundations

-   [ ] **Day 01 --- Data, Databases and Database Systems**
    -   Difference between data and information.
    -   What is a database? Why databases are used.
    -   DBMS and RDBMS: purpose, benefits and limitations.
    -   Relational databases versus NoSQL databases: differences, use
        cases and trade-offs.
    -   Tables, rows, columns, records, fields, schemas and
        relationships.
    -   OLTP and OLAP: introductory distinction.
    -   **Practice:** Identify suitable database structures for a
        college, retail store and online shopping application.
-   [ ] **Day 02 --- SQL Language, Syntax and Data Types**
    -   What SQL is and how a database engine processes SQL statements
        at a high level.
    -   SQL keywords, statements, clauses, identifiers and comments.
    -   SQL language categories: DDL, DML, DQL, DCL and TCL.
    -   Data types: integer, decimal/numeric, character, text, boolean,
        date, time, timestamp and binary types.
    -   Choosing data types based on meaning, precision and storage.
    -   SQL operators: arithmetic, comparison, logical and special
        operators.
    -   Operator precedence and use of parentheses.
    -   Install PostgreSQL; use pgAdmin and/or psql.
    -   **Practice:** Create a database and write small expressions
        using different data types and operators.
-   [ ] **Day 03 --- DDL: Creating and Managing Database Structures**
    -   CREATE DATABASE and CREATE TABLE.
    -   ALTER TABLE: add, modify or remove columns and constraints.
    -   DROP TABLE and DROP DATABASE.
    -   TRUNCATE TABLE and how it differs from DELETE and DROP.
    -   Column definitions, defaults and identity/auto-generated keys.
    -   Schema organisation and naming conventions.
    -   **Practice:** Create a retail database with customers, products,
        orders and order_items tables; alter the schema as requirements
        change.
-   [ ] **Day 04 --- Constraints, Keys and DML**
    -   Primary, foreign, candidate, alternate and composite keys.
    -   UNIQUE, NOT NULL, CHECK and DEFAULT constraints.
    -   Referential integrity and foreign-key actions.
    -   INSERT, UPDATE and DELETE.
    -   Inserting multiple rows and inserting data from a query.
    -   Safe UPDATE and DELETE practices.
    -   DML versus DDL behaviour and transaction considerations.
    -   **Practice:** Populate related tables, enforce constraints and
        test invalid inserts and updates.

## Week 2 --- Querying, Filtering and Aggregation

-   [ ] **Day 05 --- SELECT and Basic Query Structure**
    -   SELECT, FROM and column selection.
    -   DISTINCT and column/table aliases.
    -   Expressions and calculated columns.
    -   Logical query processing order: FROM, WHERE, GROUP BY, HAVING,
        SELECT, DISTINCT, ORDER BY and LIMIT (conceptual order).
    -   Scalar expressions and scalar functions.
    -   **Practice:** Retrieve meaningful subsets of records and create
        calculated output columns.
-   [ ] **Day 06 --- Filtering, Operators and Sorting**
    -   WHERE and comparison operators.
    -   AND, OR, NOT and condition precedence.
    -   IN, NOT IN, BETWEEN, LIKE and pattern matching.
    -   IS NULL and IS NOT NULL.
    -   ORDER BY, ASC, DESC, LIMIT and OFFSET.
    -   Understanding NULL, zero and empty strings as different values.
    -   **Practice:** Answer filtering questions using order dates,
        product prices, customer locations and status fields.
-   [ ] **Day 07 --- Aggregate Queries and Group Analysis**
    -   Aggregate functions: COUNT, SUM, AVG, MIN and MAX.
    -   GROUP BY on one or multiple columns.
    -   HAVING versus WHERE.
    -   COUNT(\*), COUNT(column) and COUNT(DISTINCT column).
    -   Conditional aggregation using CASE.
    -   Group-level calculations, ratios and percentages.
    -   Introductory ROLLUP, CUBE and GROUPING SETS where supported.
    -   **Practice:** Produce sales totals by month, category, region
        and customer; explain row-level versus group-level results.

## Week 3 --- JOINs and Relational Query Patterns

-   [ ] **Day 08 --- JOIN Fundamentals**
    -   Why related information is stored in separate tables.
    -   INNER JOIN and LEFT JOIN.
    -   Join keys and join conditions.
    -   Table aliases and qualified column names.
    -   One-to-one, one-to-many and many-to-many joins.
    -   Understand row multiplication and grain when joining tables.
    -   **Practice:** Join customers, orders and order_items to create
        order-level and customer-level results.
-   [ ] **Day 09 --- Advanced JOIN Types**
    -   RIGHT JOIN and FULL OUTER JOIN.
    -   CROSS JOIN and SELF JOIN.
    -   Multiple-table joins and multiple join conditions.
    -   Finding unmatched records using outer joins.
    -   Avoiding duplicate rows and incorrect aggregates after joins.
    -   **Practice:** Find customers without orders, products never sold
        and employees with their managers.
-   [ ] **Day 10 --- Set Operations and EXISTS Patterns**
    -   UNION and UNION ALL.
    -   INTERSECT and EXCEPT (or equivalent syntax in other engines).
    -   Column count, order and compatible data types in set operations.
    -   EXISTS and NOT EXISTS.
    -   IN versus EXISTS: behaviour and appropriate use.
    -   Anti-joins and semi-join patterns.
    -   **Practice:** Compare customer lists across periods and identify
        records missing from another dataset.

## Week 4 --- Data Cleaning and SQL Functions

-   [ ] **Day 11 --- NULL Handling and Data Quality**
    -   Three-valued logic: TRUE, FALSE and UNKNOWN.
    -   NULL comparisons and why `= NULL` is incorrect.
    -   COALESCE, NULLIF and CASE.
    -   Detecting missing values and incomplete records.
    -   Finding duplicate rows and duplicate business keys.
    -   Checking invalid values, outliers and referential integrity.
    -   **Practice:** Profile a messy customer or product dataset and
        write queries that identify quality issues.
-   [ ] **Day 12 --- String, Numeric and Conversion Functions**
    -   String functions: CONCAT, LENGTH/CHAR_LENGTH, SUBSTRING,
        REPLACE, TRIM, UPPER, LOWER and POSITION.
    -   Numeric functions: ROUND, FLOOR, CEILING/CEIL, ABS and MOD.
    -   Conditional functions: CASE, COALESCE and NULLIF.
    -   CAST and type conversion.
    -   Handling text-based numbers and invalid conversions.
    -   Scalar functions versus aggregate functions.
    -   **Practice:** Standardise names and product codes, clean text
        fields and calculate rounded financial metrics.
-   [ ] **Day 13 --- Date, Time and Data Transformation**
    -   DATE, TIME, TIMESTAMP and interval concepts.
    -   Extracting date parts: year, month, day and other components.
    -   Date arithmetic, intervals and date differences.
    -   DATE_TRUNC and date grouping in PostgreSQL.
    -   DATEPART and DATEADD in SQL Server; recognise equivalent
        functions in other dialects.
    -   Parsing and formatting date/time values.
    -   Time zones and consistent timestamp interpretation.
    -   **Practice:** Create daily and monthly sales summaries and
        calculate days between customer orders.

## Week 5 --- Subqueries, CTEs and Advanced Query Composition

-   [ ] **Day 14 --- Subqueries**
    -   What a subquery is and when it is useful.
    -   Scalar, single-row and multiple-row subqueries.
    -   Subqueries in SELECT, FROM and WHERE.
    -   Nested subqueries.
    -   IN, ANY, ALL and EXISTS.
    -   **Practice:** Find customers spending above average and products
        priced above their category average.
-   [ ] **Day 15 --- Correlated Subqueries**
    -   Correlated versus non-correlated subqueries.
    -   How an outer query relates to an inner query.
    -   EXISTS and NOT EXISTS with correlated conditions.
    -   Correlated aggregate queries.
    -   Common use cases: above-group average, existence checks and
        per-group comparisons.
    -   When a JOIN or window function may be clearer.
    -   **Practice:** Find employees earning above their department
        average and customers with repeat orders.
-   [ ] **Day 16 --- Common Table Expressions (CTEs)**
    -   WITH clause and CTE syntax.
    -   Single and multiple CTEs.
    -   Breaking complex queries into readable stages.
    -   CTEs with joins, aggregation and filtering.
    -   Recursive CTEs: hierarchy traversal and sequence generation.
    -   CTEs versus derived tables and subqueries.
    -   **Practice:** Build a multi-stage sales analysis with separate
        steps for cleaning, aggregation and ranking.

## Week 6 --- Window Functions and Business Analytics

-   [ ] **Day 17 --- Window Function Fundamentals**
    -   Why window functions are useful.
    -   Window functions versus GROUP BY.
    -   OVER(), PARTITION BY and ORDER BY.
    -   Window frames: ROWS and RANGE.
    -   Aggregate window functions: SUM, AVG, COUNT, MIN and MAX.
    -   **Practice:** Show each order alongside the customer's total
        spending and average order value.
-   [ ] **Day 18 --- Ranking and Row Selection**
    -   ROW_NUMBER, RANK and DENSE_RANK.
    -   NTILE and percentile concepts.
    -   Top-N records per group.
    -   FIRST_VALUE and LAST_VALUE.
    -   Selecting latest, earliest and highest-value records.
    -   Deduplication with ROW_NUMBER.
    -   **Practice:** Find the top three products per category and the
        latest order for each customer.
-   [ ] **Day 19 --- Analytical Window Functions**
    -   LAG and LEAD.
    -   Running totals and cumulative averages.
    -   Moving averages and rolling metrics.
    -   Period-over-period comparisons.
    -   Month-over-month and year-over-year growth.
    -   Percentage change and contribution.
    -   **Practice:** Analyse monthly revenue trends, purchase gaps and
        product performance changes.
-   [ ] **Day 20 --- Business Analysis with SQL**
    -   Translate business questions into query requirements.
    -   Revenue, profit, average order value and order frequency.
    -   Customer segmentation and RFM fundamentals (Recency, Frequency,
        Monetary value).
    -   Product, category and regional performance.
    -   Funnel analysis and conversion rates.
    -   Cohort analysis and customer retention fundamentals.
    -   **Practice:** Answer business questions from an e-commerce
        dataset and explain the business meaning of each result.
-   [ ] **Day 21 --- Reporting Queries, Views and Pivoting**
    -   Building reusable reporting queries.
    -   Creating, replacing/modifying and dropping views.
    -   Views versus materialized views.
    -   Conditional aggregation for dashboard-ready datasets.
    -   KPI definitions, numerator/denominator logic and NULL handling.
    -   Pivot and unpivot concepts; conditional aggregation and
        engine-specific PIVOT/UNPIVOT support.
    -   Avoiding double counting in reports.
    -   **Practice:** Prepare a monthly management report with sales,
        customers, orders, average order value and growth metrics;
        expose it through a view.

## Week 7 --- Database Design, Integrity and Transactions

-   [ ] **Day 22 --- Relational Database Design and Normalisation**
    -   Entities, attributes, relationships and ER diagrams.
    -   Primary, foreign, candidate and composite keys.
    -   Functional dependencies.
    -   First, Second and Third Normal Forms (1NF, 2NF and 3NF).
    -   BCNF overview.
    -   Insertion, update and deletion anomalies.
    -   **Practice:** Design and normalise a retail order database.
-   [ ] **Day 23 --- Analytical Data Modelling**
    -   OLTP versus OLAP in more detail.
    -   Fact tables and dimension tables.
    -   Star schema and snowflake schema.
    -   Fact table grain, measures and dimensions.
    -   Surrogate keys and natural keys.
    -   Slowly Changing Dimensions (SCD), especially Type 1 and Type 2.
    -   **Practice:** Design a star schema for sales reporting and
        identify its facts, dimensions and grain.
-   [ ] **Day 24 --- Data Integrity and Transactions**
    -   Domain, entity and referential integrity.
    -   Constraints and validation rules.
    -   ACID properties.
    -   BEGIN/START TRANSACTION, COMMIT and ROLLBACK.
    -   SAVEPOINT.
    -   Transaction isolation levels and common anomalies: dirty reads,
        non-repeatable reads and phantom reads.
    -   Locks and deadlocks: introductory understanding.
    -   **Practice:** Execute a multi-step order transaction and test
        rollback when an operation fails.

## Week 8 --- Performance, Programmability and Security

-   [ ] **Day 25 --- Indexes and Index Management**
    -   Why indexes exist and how they help data retrieval.
    -   B-tree index fundamentals.
    -   Primary-key and unique indexes.
    -   Single-column and composite indexes.
    -   Column order and selectivity in composite indexes.
    -   Creating, inspecting and dropping indexes.
    -   Index trade-offs: storage, maintenance and write performance.
    -   **Practice:** Add suitable indexes to a practice dataset and
        inspect how query plans change.
-   [ ] **Day 26 --- Query Analysis and Performance Optimisation**
    -   EXPLAIN and EXPLAIN ANALYZE in PostgreSQL.
    -   Understanding sequential scans, index scans and join strategies
        at an introductory level.
    -   Selective projection: retrieve only required columns rather than
        using SELECT \* unnecessarily.
    -   Filter early where logically appropriate.
    -   Optimising joins and choosing suitable join keys.
    -   Reducing unnecessary or repeated subqueries.
    -   Avoiding functions or implicit casts that prevent efficient
        index use.
    -   Understanding sorting, aggregation and large intermediate
        results.
    -   Query optimisation trade-offs and measuring before/after
        performance.
    -   **Practice:** Analyse a slow query, identify its bottleneck,
        improve it and document the evidence.
-   [ ] **Day 27 --- Stored Procedures, Functions and Dynamic SQL**
    -   Stored procedures and user-defined functions: purpose and
        differences.
    -   Parameters and return values.
    -   Basic procedural SQL concepts.
    -   Triggers: what they do and suitable use cases.
    -   Dynamic SQL: why it is used and its risks.
    -   Parameterised statements and SQL injection awareness.
    -   Engine-specific procedural syntax: PostgreSQL PL/pgSQL, MySQL
        routines and SQL Server T-SQL awareness.
    -   **Practice:** Create a simple database function or procedure and
        explain when application-side logic would be preferable.
-   [ ] **Day 28 --- Database Security and Access Control**
    -   Database users, roles and privileges.
    -   GRANT and REVOKE.
    -   Principle of least privilege.
    -   Schema/table-level access.
    -   Data integrity constraints as part of reliable system design.
    -   Secure handling of credentials and connection strings.
    -   SQL injection fundamentals and parameterised queries.
    -   Basic auditing and security best practices.
    -   **Practice:** Create a read-only reporting role and a separate
        role with controlled write permissions.

## Week 9 --- Database Platforms and Practical Workflows

-   [ ] **Day 29 --- PostgreSQL, MySQL and SQL Server**
    -   PostgreSQL: schemas, psql, pgAdmin, data types and
        PostgreSQL-specific features.
    -   MySQL: MySQL Workbench, common data types and MySQL-specific
        syntax.
    -   SQL Server: SSMS awareness, T-SQL, TOP, DATEPART and DATEADD.
    -   Recognise differences in identity/auto-increment syntax, date
        functions, string functions, pagination, upserts and procedural
        SQL.
    -   Understand that SQL standards and vendor-specific extensions
        coexist.
    -   **Practice:** Port a small collection of queries between
        PostgreSQL and MySQL; identify how equivalent SQL Server queries
        would differ.
-   [ ] **Day 30 --- SQLite, MariaDB and Database Tools**
    -   SQLite: file-based database, lightweight use cases and
        limitations.
    -   MariaDB: relationship to MySQL and compatibility considerations.
    -   DBeaver: connecting to and inspecting multiple database engines.
    -   Import/export workflows and schema browsing.
    -   Selecting a database engine based on application and workload
        needs.
    -   **Practice:** Open a SQLite database and connect to
        PostgreSQL/MySQL through a database client; inspect tables and
        run equivalent basic queries.
-   [ ] **Day 31 --- SQL with Python and ETL/ELT**
    -   Connect Python to PostgreSQL using a suitable driver or
        SQLAlchemy.
    -   Execute parameterised SQL queries safely.
    -   Retrieve query results into Pandas.
    -   Load CSV data into staging tables.
    -   Transform and validate records using SQL.
    -   Write processed data into target tables.
    -   ETL versus ELT.
    -   Incremental loads, upserts and basic data pipeline concepts.
    -   **Practice:** Build a small Python workflow that loads a CSV,
        validates records, transforms data with SQL and exports an
        analysis-ready dataset.
-   [ ] **Day 32 --- Backup, Restore and Schema Change Workflows**
    -   Database backup and restore fundamentals.
    -   PostgreSQL pg_dump/pg_restore and MySQL dump utility awareness.
    -   Schema migrations and controlled database changes.
    -   Version-controlling SQL scripts with Git.
    -   Organising schema, seed data, migration and analysis scripts.
    -   Basic awareness of scheduled queries and orchestration.
    -   **Practice:** Back up and restore a practice database; commit
        schema and query scripts to a Git repository.

## Final Project and Interview Preparation

-   [ ] **Day 33 --- Project: Database Design and Data Preparation**
    -   Select a realistic dataset and define the business problem.
    -   Inspect source files and document the data structure.
    -   Identify entities, relationships, keys and table grain.
    -   Design a normalised relational schema; create an analytical
        model if reporting requires it.
    -   Create tables, constraints and relationships.
    -   Load source data into staging tables.
    -   Identify and document missing, duplicate, invalid and
        inconsistent records.
    -   **Deliverable:** Database schema, ER diagram, loaded data and
        data-quality report.
-   [ ] **Day 34 --- Project: Analysis, Reporting and Optimisation**
    -   Write queries using filtering, joins, aggregation and set
        operations.
    -   Use functions, CASE, subqueries and CTEs.
    -   Apply window functions for ranking, running totals and period
        comparisons.
    -   Answer business questions and define KPIs.
    -   Create reporting views or dashboard-ready datasets.
    -   Validate totals and query results against independent
        calculations.
    -   Inspect and improve selected query plans.
    -   **Deliverable:** Documented analysis queries, validated KPIs and
        reporting outputs.
-   [ ] **Day 35 --- Project Completion, Testing and Interview
    Revision**
    -   Test NULLs, duplicates, unmatched relationships and boundary
        conditions.
    -   Check data integrity and expected query results.
    -   Review performance and document any optimisation.
    -   Connect results to Python or Power BI where appropriate.
    -   Write a README covering setup, schema, business questions, query
        logic and findings.
    -   Practise timed SQL interview questions.
    -   Explain query decisions, assumptions, edge cases and trade-offs.
    -   **Deliverable:** A reproducible SQL portfolio project with
        scripts, documentation, analysis and validated results.

------------------------------------------------------------------------

## 4. Final Project Recommendation

### Retail Sales, Customers and Inventory Analytics Database

Build a project that demonstrates both relational database knowledge and
analytical SQL.

**Possible entities/tables:**

-   customers
-   products
-   categories
-   suppliers
-   orders
-   order_items
-   payments
-   stores or outlets
-   inventory
-   calendar/date dimension (for the analytical model)

**Business questions to answer:**

1.  What are total sales and order counts by month?
2.  Which categories and products generate the highest revenue?
3.  Which customers contribute the most revenue?
4.  Who are the repeat customers and who has not purchased recently?
5.  What is the average order value by region or outlet?
6.  Which products have never been sold?
7.  Which customers made their first purchase in each month?
8.  What is the month-over-month revenue growth?
9.  What are the top three products in each category?
10. Which products have low stock relative to sales?
11. How do discounts relate to sales and profitability?
12. Which records fail data-quality or integrity checks?

**Technical requirements:**

-   Relational schema and ER diagram.
-   Appropriate keys and constraints.
-   Data import and cleaning workflow.
-   CRUD and analytical queries.
-   JOINs, set operations, subqueries and CTEs.
-   Window functions.
-   Views and KPI reporting queries.
-   Indexes and query plan analysis.
-   Transaction examples.
-   Python or BI integration.
-   README, data dictionary and reproducible SQL scripts.

The project should demonstrate how you approach a business question, not
merely how many SQL commands you can use.

------------------------------------------------------------------------

## 5. SQL Interview Preparation Checklist

Practise these patterns using unfamiliar datasets. Focus on explaining
the logic, not memorising solutions.

  -----------------------------------------------------------------------
  Area                                Question patterns
  ----------------------------------- -----------------------------------
  Basic SQL                           Filter, sort and retrieve records
                                      using multiple conditions

  DDL and constraints                 Design tables and enforce
                                      primary/foreign keys and validation
                                      rules

  Aggregation                         Department-wise salary averages,
                                      monthly sales and category totals

  JOINs                               Customers without orders, products
                                      never sold and multi-table
                                      reporting

  Set operations                      Compare records across two datasets

  NULL and data cleaning              Find missing values, duplicates and
                                      invalid records

  Subqueries                          Employees earning above department
                                      average

  CTEs                                Break multi-step business analysis
                                      into readable stages

  Window functions                    Second-highest salary, top three
                                      per group and running totals

  Date analysis                       Month-over-month growth and
                                      customer purchase intervals

  Customer analytics                  First purchase, repeat purchase,
                                      retention and segmentation

  Data modelling                      Design an order database or a sales
                                      star schema

  Transactions                        Explain ACID and demonstrate
                                      rollback

  Indexes                             Explain index selection and its
                                      trade-offs

  Optimisation                        Read an execution plan and improve
                                      a slow query

  Security                            Explain roles, permissions and SQL
                                      injection prevention

  Business cases                      Calculate revenue, retention,
                                      conversion and product performance
  -----------------------------------------------------------------------

**Practice standard:** For each problem, state the input tables,
expected output grain, assumptions, query logic, edge cases and why the
chosen approach is suitable.

------------------------------------------------------------------------

## 6. Topics to Study After the Roadmap

These are valuable extensions. They should not replace the core SQL
practice in the 35-day plan.

### Advanced SQL and Database Development

-   Advanced recursive CTEs and hierarchy queries.
-   Advanced window frames and statistical functions.
-   Advanced pivot/unpivot patterns.
-   Dynamic SQL and prepared statements in more depth.
-   Stored procedures, triggers and functions in a chosen database
    engine.
-   Partitioning and materialized view maintenance.
-   Advanced indexing strategies.
-   Concurrency, locking and deadlock troubleshooting.
-   Database monitoring, auditing and recovery planning.

### Data Engineering and Modern Data Platforms

-   Data warehouse architecture in depth.
-   Snowflake, BigQuery and Amazon Redshift.
-   Partitioning and clustering in analytical warehouses.
-   dbt fundamentals and SQL-based transformation workflows.
-   Change Data Capture (CDC).
-   Advanced incremental loading and pipeline design.
-   Data quality testing and monitoring.
-   Workflow orchestration with tools such as Airflow.

### Role-Specific Priorities

  -----------------------------------------------------------------------
  Career direction                    Further SQL focus
  ----------------------------------- -----------------------------------
  Data Analyst                        Business queries, joins,
                                      aggregation, CTEs, window
                                      functions, data cleaning and KPI
                                      reporting

  Data Scientist                      Feature extraction, cohort
                                      analysis, statistical aggregation,
                                      analytical datasets and SQL with
                                      Python

  BI Analyst                          Dimensional modelling, star
                                      schemas, reporting views, KPI
                                      definitions and Power BI
                                      integration

  Data Engineer                       ETL/ELT, incremental loads,
                                      warehouse SQL, partitioning, data
                                      quality and orchestration

  SQL/Database Developer              Procedures, functions, triggers,
                                      transactions, indexing, execution
                                      plans and security

  Backend Developer                   Schema design, transactions,
                                      constraints, parameterised queries,
                                      migrations and application-database
                                      integration
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 7. Recommended Practice Resources

1.  [PostgreSQL Documentation](https://www.postgresql.org/docs/) ---
    Main database reference and SQL features.
2.  [MySQL Reference Manual](https://dev.mysql.com/doc/refman/8.4/en/)
    --- MySQL syntax and database concepts.
3.  [SQLBolt](https://sqlbolt.com/) --- Interactive introductory SQL
    exercises.
4.  [PGExercises](https://pgexercises.com/) --- PostgreSQL exercises
    from basic queries to joins and aggregation.
5.  [HackerRank SQL](https://www.hackerrank.com/domains/sql) ---
    Structured SQL challenges.
6.  [DataLemur](https://datalemur.com/) --- Analytics-oriented SQL
    interview questions.
7.  [LeetCode Database](https://leetcode.com/problemset/database/) ---
    Query problem-solving practice.
8.  [Kaggle Datasets](https://www.kaggle.com/datasets) --- Real-world
    datasets for analysis and project work.

Use PostgreSQL for the majority of hands-on work. Learn the concepts
deeply in one engine, then practise translating queries and recognising
differences in MySQL and SQL Server.

------------------------------------------------------------------------

## 8. Daily Completion Standard

Before checking off a day, confirm that you have:

-   [ ] Understood the topic and can explain it in your own words.
-   [ ] Written and executed examples independently.
-   [ ] Completed the practical task.
-   [ ] Understood the output and can explain why it is correct.
-   [ ] Tested NULLs, duplicates and boundary cases where relevant.
-   [ ] Recorded important notes, mistakes and questions.
-   [ ] Saved relevant SQL scripts and project work.

## 9. Expected Capabilities After Completion

After completing this roadmap and continuing regular practice, you
should be able to:

1.  Explain relational database concepts and the role of SQL.
2.  Create and modify database structures using DDL.
3.  Insert, update, delete and retrieve data safely.
4.  Write complex queries using joins, set operations, subqueries and
    CTEs.
5.  Clean, validate and transform imperfect data.
6.  Use string, numeric, date/time and conditional functions.
7.  Apply window functions to analytical problems.
8.  Analyse customers, products, sales, trends and business KPIs.
9.  Design normalised relational schemas and introductory dimensional
    models.
10. Understand transactions, isolation, indexes and query execution
    plans.
11. Recognise stored procedures, functions, dynamic SQL and database
    security concepts.
12. Work with PostgreSQL and adapt core SQL knowledge to MySQL and SQL
    Server.
13. Connect SQL with Python and BI workflows.
14. Present and explain a reproducible SQL portfolio project.


