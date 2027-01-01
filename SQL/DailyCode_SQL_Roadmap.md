# SQL Learning Roadmap

**Duration:** 43 days (6 weeks)  
**Primary database:** PostgreSQL  
**Secondary database:** MySQL

## Practice platforms

- [SQLBolt](https://sqlbolt.com/) — SQL fundamentals and interactive exercises.
- [PGExercises](https://pgexercises.com/) — PostgreSQL query practice.
- [HackerRank SQL](https://www.hackerrank.com/domains/sql) — topic-wise SQL problems.
- [DataLemur](https://datalemur.com/) — analytics and interview-style SQL questions.
- [LeetCode Database](https://leetcode.com/problemset/database/) — SQL problem solving.

## Database environment

- PostgreSQL as the primary learning and implementation environment.
- MySQL for syntax comparison and compatibility practice.
- Use pgAdmin, psql or DBeaver to execute and manage queries.
- Begin with a relational retail dataset containing `customers`, `products`, `orders` and `order_items`.
- Use a larger real-world dataset for data cleaning, analytical SQL and the final project.

## Progress tracker

Use the checkboxes below to track your 30-day consistency. GitHub will let you tick each item directly in this README.

- [x] Day 01
- [x] Day 02
- [x] Day 03
- [x] Day 04
- [x] Day 05
- [x] Day 06
- [x] Day 07
- [] Day 08
- [] Day 09
- [] Day 10
- [] Day 11
- [] Day 12
- [] Day 13
- [] Day 14
- [] Day 15
- [] Day 16
- [] Day 17
- [] Day 18
- [] Day 19
- [] Day 20
- [] Day 21
- [] Day 22
- [] Day 23
- [] Day 24
- [] Day 25
- [] Day 26
- [] Day 27
- [] Day 28
- [] Day 29
- [] Day 30
- [] Day 31
- [] Day 32
- [] Day 33
- [] Day 34
- [] Day 35
- [] Day 36
- [] Day 37
- [] Day 38
- [] Day 39
- [] Day 40
- [] Day 41
- [] Day 42
- [] Day 43

---

## Day-wise plan

### Week 1 — Relational databases and SQL foundations

#### Day 1: Database and relational model
- **Concepts:** Data vs information; DBMS/RDBMS; tables, rows, columns; schemas; entities and attributes; relational model; one-to-one, one-to-many and many-to-many relationships; primary, foreign, candidate and composite keys.
- **Code / implementation:** Sketch a small college or retail schema. Create a PostgreSQL database and inspect it in pgAdmin, psql or DBeaver.
- **Notes:** Define database vocabulary, keys, relationships and referential integrity in your own words.
- **Problems:** Create an ER sketch with at least 4 related tables. Identify the grain and key of each table.

#### Day 2: SQL environment, types and DDL
- **Concepts:** SQL command families (DDL, DML, DQL, DCL, TCL); database/schema/table; CREATE, ALTER, DROP; numeric precision; text; boolean; date/timestamp; identity columns; NULL; defaults.
- **Code / implementation:** Create customers, products, orders and order_items. Choose suitable types and primary/foreign keys.
- **Notes:** Record PostgreSQL syntax and note MySQL equivalents where they differ.
- **Problems:** Create tables with NOT NULL, UNIQUE, CHECK, DEFAULT, PRIMARY KEY and FOREIGN KEY constraints.

#### Day 3: Insert, update, delete and safe data changes
- **Concepts:** INSERT single/multiple rows; INSERT…SELECT; UPDATE; DELETE; TRUNCATE vs DELETE vs DROP; RETURNING; safe predicates.
- **Code / implementation:** Insert sample data, update selected records, delete test records, and inspect affected rows.
- **Notes:** Note which commands change data or structure and how to avoid accidental full-table changes.
- **Problems:** Write CRUD scripts and demonstrate a rollback-safe update/delete in a test transaction.

#### Day 4: SELECT, filtering and sorting
- **Concepts:** SELECT columns; aliases; DISTINCT; WHERE; comparison and logical operators; precedence; IN, BETWEEN, LIKE/ILIKE; ORDER BY; LIMIT/OFFSET.
- **Code / implementation:** Write queries against a small retail dataset with multiple filters and sort orders.
- **Notes:** Record SQL logical processing order and operator precedence.
- **Problems:** Solve 12 basic query tasks, including NULL checks and multi-condition filters.

#### Day 5: NULL semantics and conditional expressions
- **Concepts:** Three-valued logic; IS NULL; COALESCE; NULLIF; CASE; conditional labels; NULL behaviour in comparisons and aggregates.
- **Code / implementation:** Classify customers/products with CASE and handle missing values using COALESCE/NULLIF.
- **Notes:** Note NULL vs zero vs empty string; NOT IN pitfalls when NULL is present.
- **Problems:** Solve 8 conditional-query exercises and explain each NULL-related result.

#### Day 6: Expressions, functions and data conversion
- **Concepts:** Arithmetic expressions; CAST; string functions; numeric functions; type compatibility; safe conversion; CONCAT, TRIM, LOWER, UPPER, SUBSTRING, REPLACE, ROUND, ABS.
- **Code / implementation:** Standardise names and product codes; convert text values; derive calculated columns.
- **Notes:** Create a function reference with input, output and dialect notes.
- **Problems:** Clean a deliberately inconsistent customer/product sample.

#### Day 7: Week 1 review and SQL problem set
- **Concepts:** Review schema, DDL, CRUD, filtering, NULL logic and expressions; query debugging.
- **Code / implementation:** Recreate the schema from memory and write a set of queries without notes.
- **Notes:** Summarise syntax, common errors and key concepts.
- **Problems:** Complete 15 mixed questions; mark each as independent, hint-assisted or solution-assisted.

### Week 2 — Aggregation, joins and relational reasoning

#### Day 8: Aggregate functions and GROUP BY
- **Concepts:** COUNT, SUM, AVG, MIN, MAX; GROUP BY one/multiple columns; COUNT(*), COUNT(column), COUNT(DISTINCT); WHERE vs HAVING.
- **Code / implementation:** Build product, customer, city and monthly sales summaries.
- **Notes:** Record aggregate behaviour with NULLs and grouping rules.
- **Problems:** Solve 10 aggregation problems.

#### Day 9: Conditional aggregation and KPI calculations
- **Concepts:** SUM(CASE…), COUNT(CASE…), FILTER in PostgreSQL; ratios; percentages; weighted vs unweighted averages; safe division with NULLIF.
- **Code / implementation:** Calculate revenue, order count, average order value, repeat-customer count and category contribution.
- **Notes:** Document KPI numerator, denominator, grain and exclusions.
- **Problems:** Build a one-query sales KPI summary and validate calculations manually.

#### Day 10: JOIN fundamentals and join cardinality
- **Concepts:** INNER JOIN, LEFT JOIN; primary/foreign key matching; one-to-many and many-to-many; row multiplication; join grain.
- **Code / implementation:** Join customers, orders and order_items. Count rows before and after each join.
- **Notes:** Write a join checklist: key, cardinality, grain, expected row count.
- **Problems:** Solve 8 join tasks and explain why row counts change.

#### Day 11: Advanced joins and anti/semi joins
- **Concepts:** RIGHT/FULL OUTER JOIN; CROSS JOIN; SELF JOIN; multi-table joins; unmatched rows; EXISTS/NOT EXISTS; anti-join and semi-join patterns.
- **Code / implementation:** Find customers without orders, products never sold, employee-manager pairs and missing dimension records.
- **Notes:** Note when EXISTS is clearer than a join and how to avoid duplicate output rows.
- **Problems:** Solve 8 problems including unmatched and hierarchical relationships.

#### Day 12: Join fanout, deduplication and aggregation traps
- **Concepts:** Fanout; many-to-many joins; pre-aggregation; DISTINCT misuse; duplicate business keys; deduplication with ROW_NUMBER.
- **Code / implementation:** Create a query that produces a wrong total due to join fanout, diagnose it, then fix it.
- **Notes:** Record how to validate a join and preserve the intended grain.
- **Problems:** Complete 5 debugging exercises where the output looks plausible but is wrong.

#### Day 13: Set operations and relational query patterns
- **Concepts:** UNION vs UNION ALL; INTERSECT; EXCEPT; compatible column types; EXISTS; NOT EXISTS; IN; correlated subquery introduction.
- **Code / implementation:** Compare customer lists across periods and reconcile two datasets.
- **Notes:** Note duplicate elimination and NULL considerations for set operations.
- **Problems:** Solve 6 set-operation and existence problems.

#### Day 14: Week 2 review and relational case study
- **Concepts:** Mixed aggregation, joins, set operations, grain, fanout and KPI logic.
- **Code / implementation:** Analyse a retail dataset with at least 5 related tables.
- **Notes:** Create a one-page join and aggregation decision guide.
- **Problems:** Complete 15 mixed problems and a mini sales analysis.

### Week 3 — Data preparation, dates, subqueries and CTEs

#### Day 15: Data quality assessment
- **Concepts:** Missingness, duplicate rows vs duplicate business keys, invalid ranges, inconsistent categories, orphan records, referential integrity and profiling.
- **Code / implementation:** Profile a messy dataset: counts, distinct values, NULL rates, ranges and duplicate keys.
- **Notes:** Create a data-quality checklist and distinguish detection from correction.
- **Problems:** Write queries that detect at least 8 data-quality issues.

#### Day 16: Data cleaning and standardisation
- **Concepts:** TRIM, LOWER, UPPER, REPLACE, CASE, COALESCE, NULLIF; normalising categories; staging vs modifying source records.
- **Code / implementation:** Clean a staging copy of a customer/product dataset and retain original raw values.
- **Notes:** Note reversible transformations and why raw data should be preserved.
- **Problems:** Produce a cleaned dataset and a quality-issue summary.

#### Day 17: Date and time fundamentals
- **Concepts:** DATE, TIME, TIMESTAMP, intervals; EXTRACT/DATE_PART; date arithmetic; DATE_TRUNC; parsing/formatting; time zones; inclusive/exclusive boundaries.
- **Code / implementation:** Create daily, weekly and monthly sales summaries; calculate days between orders.
- **Notes:** Record date boundary pitfalls, time-zone assumptions and dialect differences.
- **Problems:** Solve 8 date-filtering and date-calculation problems.

#### Day 18: Subqueries
- **Concepts:** Scalar, multi-row, correlated and non-correlated subqueries; subqueries in SELECT, FROM and WHERE; IN, ANY, ALL, EXISTS.
- **Code / implementation:** Find above-average spenders, products above category average and employees above department average.
- **Notes:** Compare subqueries with joins and CTEs; note when correlation is expensive or clearer.
- **Problems:** Solve 8 subquery problems.

#### Day 19: CTEs and query decomposition
- **Concepts:** WITH; multiple CTEs; readable stages; CTEs with joins/aggregations; derived tables; logical query processing order.
- **Code / implementation:** Build a multi-stage sales query: filter, clean, aggregate, rank and select.
- **Notes:** Write a query plan in plain English before writing SQL.
- **Problems:** Solve 5 multi-step questions using CTEs.

#### Day 20: Recursive CTEs and hierarchical data
- **Concepts:** Anchor and recursive members; termination; hierarchy traversal; organisational trees; sequences; cycle awareness.
- **Code / implementation:** Represent an employee hierarchy or category tree and query descendants.
- **Notes:** Note recursive query termination and engine-specific syntax.
- **Problems:** Complete 2 hierarchy exercises and 2 sequence exercises.

#### Day 21: Week 3 review and data-cleaning case study
- **Concepts:** Data profiling, cleaning, dates, subqueries, CTEs and recursive query basics.
- **Code / implementation:** Take a messy CSV, load it into staging tables, profile it and create cleaned outputs.
- **Notes:** Document assumptions, data issues and transformations.
- **Problems:** Complete 12 mixed problems and submit a short data-quality report.

### Week 4 — Window functions and analytical SQL

#### Day 22: Window function fundamentals
- **Concepts:** OVER; PARTITION BY; ORDER BY; difference from GROUP BY; window aggregates; window frames introduction.
- **Code / implementation:** Calculate each customer's lifetime spend alongside individual order rows.
- **Notes:** Record partition, ordering and frame as three separate choices.
- **Problems:** Solve 6 window aggregate problems.

#### Day 23: Ranking and top-N analysis
- **Concepts:** ROW_NUMBER, RANK, DENSE_RANK, NTILE; ties; top-N per group; first/latest/highest row selection.
- **Code / implementation:** Find top 3 products per category, latest order per customer and salary ranks by department.
- **Notes:** Note deterministic ordering and tie-breaking columns.
- **Problems:** Solve 8 ranking and row-selection problems.

#### Day 24: Offset and value window functions
- **Concepts:** LAG, LEAD, FIRST_VALUE, LAST_VALUE; default values; frame behaviour.
- **Code / implementation:** Calculate days between purchases, previous-month sales and first/last events.
- **Notes:** Explain why LAST_VALUE can surprise without an explicit frame.
- **Problems:** Solve 6 problems using LAG/LEAD and value functions.

#### Day 25: Running totals, moving averages and frames
- **Concepts:** ROWS vs RANGE; unbounded preceding; current row; rolling windows; cumulative sums and averages.
- **Code / implementation:** Build running revenue, 7-day moving average and rolling order counts.
- **Notes:** Record window-frame syntax and peer/tie behaviour.
- **Problems:** Solve 6 cumulative and rolling metric problems.

#### Day 26: Period-over-period and time-series analysis
- **Concepts:** Month-over-month/year-over-year; percentage change; missing periods; calendar/date spine; zero vs absent periods.
- **Code / implementation:** Build monthly revenue growth and customer purchase-gap analysis.
- **Notes:** Note denominator-zero handling and missing-month treatment.
- **Problems:** Solve 5 period-comparison problems.

#### Day 27: Advanced analytical patterns
- **Concepts:** Gaps and islands; consecutive-day streaks; sessionisation basics; cohort assignment; retention; funnel conversion; percentile/distribution functions.
- **Code / implementation:** Analyse user events or purchases to derive sessions, cohorts and retention tables.
- **Notes:** Define event grain, cohort date, active definition and funnel stages precisely.
- **Problems:** Complete 4 advanced analytical SQL case questions.

#### Day 28: Week 4 review and analytical challenge
- **Concepts:** Combine CTEs, joins, conditional aggregation and window functions.
- **Code / implementation:** Answer a set of business questions from an e-commerce or event dataset.
- **Notes:** Write explanations for the business meaning and limitations of each metric.
- **Problems:** Complete 12 mixed window/analytics problems under timed conditions.

### Week 5 — Data modelling, transactions and performance

#### Day 29: Relational design and normalisation
- **Concepts:** ER diagrams; functional dependencies; 1NF, 2NF, 3NF; BCNF overview; insertion/update/deletion anomalies; surrogate and natural keys.
- **Code / implementation:** Design and normalise a retail order database.
- **Notes:** Record when normalisation helps and when analytics models intentionally denormalise.
- **Problems:** Create an ERD and explain each key and relationship.

#### Day 30: Analytical modelling and warehouse concepts
- **Concepts:** OLTP vs OLAP; fact/dimension tables; grain; star/snowflake schema; measures/dimensions; surrogate keys; date dimensions; SCD Type 1/2; snapshot vs transaction facts.
- **Code / implementation:** Design a star schema for sales or subscription analytics.
- **Notes:** Write a grain statement for every fact table; note additive/semi-additive/non-additive measures.
- **Problems:** Create a small dimensional model and map source tables into it.

#### Day 31: Views, temporary tables and reusable datasets
- **Concepts:** Views; materialized views; temporary tables; CTAS; reporting layers; refresh considerations.
- **Code / implementation:** Create reusable views and temporary analysis tables for KPI reporting.
- **Notes:** Compare a view, materialized view, CTE and temp table.
- **Problems:** Build a reporting layer with at least 3 reusable views/queries.

#### Day 32: Transactions and ACID
- **Concepts:** BEGIN/COMMIT/ROLLBACK; SAVEPOINT; atomicity, consistency, isolation, durability; constraints; safe updates.
- **Code / implementation:** Run a multi-step order transaction and intentionally roll it back on failure.
- **Notes:** Record when a transaction should start/end and why partial writes are risky.
- **Problems:** Demonstrate commit, rollback and savepoint in a practice database.

#### Day 33: Concurrency and integrity
- **Concepts:** Isolation levels; dirty/non-repeatable/phantom reads; locks; deadlocks; optimistic awareness; unique constraints and race-condition prevention.
- **Code / implementation:** Use two sessions to observe a simple concurrent update or locking example, if environment permits.
- **Notes:** Summarise concurrency anomalies and practical safeguards.
- **Problems:** Answer scenario questions about duplicate inserts and conflicting updates.

#### Day 34: Indexes and query performance
- **Concepts:** B-tree; primary/unique; single/composite; column order; selectivity; partial/expression indexes awareness; write/storage trade-offs; sargability.
- **Code / implementation:** Add indexes to a sufficiently large sample table and compare selected query plans.
- **Notes:** Record which predicates can use indexes and why indexes are not always beneficial.
- **Problems:** Explain 4 query-plan examples and propose an index for each.

#### Day 35: Execution plans and optimisation practice
- **Concepts:** EXPLAIN, EXPLAIN ANALYZE; sequential/index scans; join strategies; estimates vs actual rows; sorting; filtering early; avoiding SELECT *; query rewrites.
- **Code / implementation:** Inspect a slow query, identify the expensive step, change the query or index and compare plans.
- **Notes:** Record evidence before claiming a query is faster; distinguish plan cost from elapsed time.
- **Problems:** Optimise 3 queries and write a before/after explanation.

### Week 6 — Python integration, industry workflow and portfolio

#### Day 36: SQL with Python
- **Concepts:** DB drivers; SQLAlchemy overview; connection lifecycle; parameterised queries; SQL injection; fetching results; Pandas read_sql.
- **Code / implementation:** Connect Python to PostgreSQL, run parameterised queries and load results into Pandas.
- **Notes:** Record safe parameter handling and connection/error handling.
- **Problems:** Build a Python script that extracts a filtered dataset and saves a validated output.

#### Day 37: ETL/ELT and staging workflows
- **Concepts:** Extract/load/transform; staging and target tables; batch loads; validation; idempotency; upsert; incremental loads and watermarks.
- **Code / implementation:** Load CSV data into staging, validate it, transform it and insert/update target tables.
- **Notes:** Document raw/staging/curated layers and repeatable load design.
- **Problems:** Build a repeatable load that can run twice without duplicating records.

#### Day 38: Data quality testing and reconciliation
- **Concepts:** Uniqueness, not-null, accepted values, relationships, freshness, row counts, totals reconciliation, anomaly checks.
- **Code / implementation:** Write SQL checks for a dataset and compare source vs transformed totals.
- **Notes:** Create a test catalogue with expected result and failure meaning.
- **Problems:** Add at least 10 data-quality assertions to the project.

#### Day 39: SQL dialects and database tools
- **Concepts:** PostgreSQL as primary; MySQL syntax; SQL Server/T-SQL awareness; SQLite use cases; DBeaver; LIMIT/TOP, date/string functions, identity/auto-increment, upsert and type differences.
- **Code / implementation:** Port 8 queries between PostgreSQL and MySQL; connect to a second engine if available.
- **Notes:** Maintain a dialect differences sheet; do not try to learn every engine at once.
- **Problems:** Demonstrate equivalent queries and document unsupported/different syntax.

#### Day 40: Practical database operations
- **Concepts:** Backup/restore basics; users/roles; GRANT/REVOKE; least privilege; schema migrations; environment configuration; scheduled jobs awareness.
- **Code / implementation:** Back up and restore a practice database; create a least-privilege read-only role if supported.
- **Notes:** Record safe handling of credentials and separation of development/test data.
- **Problems:** Complete a reproducible setup and restore exercise.

#### Day 41: Portfolio project: scope, schema and loading
- **Concepts:** Choose business problem; define questions/KPIs; inspect dataset; establish grain; design schema; load raw data; profile quality.
- **Code / implementation:** Set up project data, schema, constraints, staging tables and documented assumptions.
- **Notes:** Maintain a data dictionary and KPI definition sheet.
- **Problems:** Deliver schema/ERD, loaded data and a quality profile.

#### Day 42: Portfolio project: analysis and reporting
- **Concepts:** Use joins, aggregates, CASE, subqueries, CTEs, windows, date analysis and business metrics.
- **Code / implementation:** Answer 10–15 business questions; create views/reporting queries; validate totals and edge cases.
- **Notes:** Explain query logic, assumptions, metric definitions and limitations.
- **Problems:** Deliver a set of tested, commented analytical SQL queries.

#### Day 43: Portfolio project: optimisation, presentation and interview review
- **Concepts:** Review query plans; tune selected queries; Python/Power BI connection; README; interview patterns; timed practice.
- **Code / implementation:** Connect the database to Python or Power BI; create a concise report; document setup and findings.
- **Notes:** Write project summary, technical decisions, limitations and future improvements.
- **Problems:** Deliver a reproducible portfolio project and complete a timed mixed SQL assessment.

## Milestones

| Week | Focus |
|---|---|
| 1 | Relational database concepts, SQL foundations, CRUD, filtering and expressions. |
| 2 | Aggregation, KPI calculations, joins, set operations and relational reasoning. |
| 3 | Data profiling, cleaning, date/time operations, subqueries and CTEs. |
| 4 | Window functions, ranking, time-series analysis and advanced analytical SQL. |
| 5 | Relational and dimensional modelling, transactions, indexes and query optimisation. |
| 6 | Python integration, ETL/ELT workflows, data-quality testing and portfolio project. |
