USE student_management;

-- 1. Display all students
SELECT * FROM students;

-- 2. Find students from the Computer Science department
SELECT student_id, first_name, last_name, email
FROM students
WHERE department = 'Computer Science'
ORDER BY last_name;

-- 3. List students with their enrolled courses (INNER JOIN)
SELECT
    s.student_id,
    CONCAT(s.first_name, ' ', s.last_name) AS student_name,
    c.course_name,
    e.enrollment_date
FROM enrollments e
INNER JOIN students s ON e.student_id = s.student_id
INNER JOIN courses c ON e.course_id = c.course_id
ORDER BY student_name, c.course_name;

-- 4. Calculate the average mark for each course
SELECT
    c.course_name,
    ROUND(AVG(m.marks_obtained), 2) AS average_marks
FROM marks m
INNER JOIN enrollments e ON m.enrollment_id = e.enrollment_id
INNER JOIN courses c ON e.course_id = c.course_id
GROUP BY c.course_id, c.course_name
ORDER BY average_marks DESC;

-- 5. Find students with an average mark of 80 or more
SELECT
    s.student_id,
    CONCAT(s.first_name, ' ', s.last_name) AS student_name,
    ROUND(AVG(m.marks_obtained), 2) AS average_marks
FROM students s
INNER JOIN enrollments e ON s.student_id = e.student_id
INNER JOIN marks m ON e.enrollment_id = m.enrollment_id
GROUP BY s.student_id, s.first_name, s.last_name
HAVING AVG(m.marks_obtained) >= 80
ORDER BY average_marks DESC;

-- 6. Find courses with no students enrolled (LEFT JOIN)
SELECT c.course_id, c.course_name
FROM courses c
LEFT JOIN enrollments e ON c.course_id = e.course_id
WHERE e.enrollment_id IS NULL;

-- 7. Find marks higher than the overall average (subquery)
SELECT
    s.first_name,
    s.last_name,
    c.course_name,
    m.marks_obtained
FROM marks m
JOIN enrollments e ON m.enrollment_id = e.enrollment_id
JOIN students s ON e.student_id = s.student_id
JOIN courses c ON e.course_id = c.course_id
WHERE m.marks_obtained > (SELECT AVG(marks_obtained) FROM marks)
ORDER BY m.marks_obtained DESC;

-- 8. Count students in each department
SELECT department, COUNT(*) AS student_count
FROM students
GROUP BY department
ORDER BY student_count DESC;

-- 9. Update one student's department (example; optional)
-- UPDATE students
-- SET department = 'Information Technology'
-- WHERE student_id = 1;

-- 10. Delete example (commented out to protect sample data)
-- DELETE FROM enrollments WHERE enrollment_id = 10;
