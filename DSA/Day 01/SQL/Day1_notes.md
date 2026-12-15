-- DAY 01: SQL NOTES
-- Data Engineering 2029

-- 1. SQL
-- SQL = Structured Query Language
-- Used to communicate with databases.

-- 2. Database
-- A database stores organized data.

-- 3. Table
-- A table contains rows and columns.

-- 4. SELECT
-- Used to retrieve data.

SELECT * FROM students;

SELECT name FROM students;

-- 5. WHERE
-- Used to filter records.

SELECT * FROM students
WHERE age > 18;

-- 6. AND
-- Both conditions must be true.

SELECT * FROM students
WHERE age > 18 AND city = 'Madurai';

-- 7. OR
-- At least one condition must be true.

SELECT * FROM students
WHERE city = 'Madurai' OR city = 'Chennai';
-- 8. IN
-- Checks multiple possible values.

SELECT * FROM students
WHERE city IN ('Madurai', 'Chennai');

-- 9. BETWEEN
-- Checks a range of values.

SELECT * FROM students
WHERE age BETWEEN 18 AND 25;

-- 10. LIKE
-- Searches for a pattern.

SELECT * FROM students
WHERE name LIKE 'A%';

-- 11. DISTINCT
-- Removes duplicate values.

SELECT DISTINCT city FROM students;

-- 12. ORDER BY
-- Sorts records.

SELECT * FROM students
ORDER BY age ASC;

SELECT * FROM students
ORDER BY age DESC;

-- 13. LIMIT
-- Restricts the number of rows.

SELECT * FROM students
LIMIT 5;

-- 14. INNER JOIN
-- Combines matching records from two tables.

SELECT *
FROM students
INNER JOIN marks
ON students.id = marks.student_id;

-- 15. JOIN with selected columns

SELECT students.name, marks.score
FROM students
INNER JOIN marks
ON students.id = marks.student_id;
