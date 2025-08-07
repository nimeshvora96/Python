
-- // student table
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    admission_date DATE NOT NULL
);

-- // marks
CREATE TABLE marks (
    id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL,
    subject TEXT NOT NULL,
    score INTEGER NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(id)
);
-- this is for Names of students who scored more than 85 in all subjects

SELECT s.name
FROM students s
JOIN marks m ON s.id = m.student_id
GROUP BY s.id, s.name
HAVING MIN(m.score) > 85;

-- this for Average score of students in each department /

SELECT s.department, AVG(m.score) AS avg_score
FROM students s
JOIN marks m ON s.id = m.student_id
GROUP BY s.department;

-- this for Students admitted in the last 6 months and average score > 80

SELECT s.name
FROM students s
JOIN marks m ON s.id = m.student_id
WHERE s.admission_date >= DATE_SUB(CURDATE(), INTERVAL 6 MONTH)
GROUP BY s.id, s.name
HAVING AVG(m.score) > 80;




