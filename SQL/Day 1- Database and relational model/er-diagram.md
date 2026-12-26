# Day 01 – College Database ER Diagram

## Entity Relationship Diagram

```mermaid
erDiagram
    DEPARTMENTS ||--o{ STUDENTS : has
    DEPARTMENTS ||--o{ COURSES : offers
    STUDENTS ||--o{ ENROLLMENTS : makes
    COURSES ||--o{ ENROLLMENTS : includes

    DEPARTMENTS {
        INT department_id PK
        VARCHAR department_name UK
    }

    STUDENTS {
        INT student_id PK
        VARCHAR student_name
        VARCHAR email UK
        INT department_id FK
    }

    COURSES {
        INT course_id PK
        VARCHAR course_name
        INT department_id FK
    }

    ENROLLMENTS {
        INT enrollment_id PK
        INT student_id FK
        INT course_id FK
        DATE enrollment_date
    }
```

## Table Details

| Table | Primary Key | Foreign Keys | Grain |
|---|---|---|---|
| DEPARTMENTS | department_id | None | One row per department |
| STUDENTS | student_id | department_id | One row per student |
| COURSES | course_id | department_id | One row per course |
| ENROLLMENTS | enrollment_id | student_id, course_id | One row per student-course enrollment |

## Relationships

1. **DEPARTMENTS → STUDENTS:** One department can have multiple students. Each student belongs to at most one department.
2. **DEPARTMENTS → COURSES:** One department can offer multiple courses. Each course belongs to one department.
3. **STUDENTS → ENROLLMENTS:** One student can have multiple enrollments. Each enrollment belongs to one student.
4. **COURSES → ENROLLMENTS:** One course can have multiple enrollments. Each enrollment belongs to one course.

## Constraints

- All primary keys uniquely identify records.
- `STUDENTS.department_id` references `DEPARTMENTS.department_id`.
- `COURSES.department_id` references `DEPARTMENTS.department_id`.
- `ENROLLMENTS.student_id` references `STUDENTS.student_id`.
- `ENROLLMENTS.course_id` references `COURSES.course_id`.
- `STUDENTS.email` must be unique when provided.
- The combination of `student_id` and `course_id` in ENROLLMENTS must be unique.

**Legend:**
- PK – Primary Key
- FK – Foreign Key
- UK – Unique Key
- `||` – Exactly one
- `o{` – Zero or many