-- ===========================================================
-- SCHOOL MANAGEMENT SYSTEM DATABASE
-- ===========================================================

DROP DATABASE IF EXISTS school_management;

CREATE DATABASE school_management;

USE school_management;

-- ===========================================================
-- USERS TABLE
-- ===========================================================

CREATE TABLE users (

    id INT AUTO_INCREMENT PRIMARY KEY,

    name VARCHAR(100) NOT NULL,

    username VARCHAR(100) UNIQUE NOT NULL,

    email VARCHAR(150) UNIQUE NOT NULL,

    password VARCHAR(255) NOT NULL,

    role ENUM('Admin','Teacher') DEFAULT 'Admin',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

INSERT INTO users
(
name,
username,
email,
password,
role
)

VALUES
(
'Administrator',
'admin',
'admin@gmail.com',
'admin123',
'Admin'
);

-- ===========================================================
-- STUDENTS TABLE
-- ===========================================================

CREATE TABLE students (

    id INT AUTO_INCREMENT PRIMARY KEY,

    roll_no INT UNIQUE NOT NULL,

    admission_no VARCHAR(30) UNIQUE NOT NULL,

    first_name VARCHAR(100) NOT NULL,

    last_name VARCHAR(100) NOT NULL,

    gender ENUM('Male','Female','Other'),

    dob DATE,

    class VARCHAR(30),

    division VARCHAR(10),

    father_name VARCHAR(100),

    mother_name VARCHAR(100),

    parent_mobile VARCHAR(15),

    student_mobile VARCHAR(15),

    email VARCHAR(150),

    username VARCHAR(100) UNIQUE NOT NULL,

    password VARCHAR(255) NOT NULL,

    address TEXT,

    photo VARCHAR(255),

    admission_date DATE,

    status ENUM('Active','Inactive') DEFAULT 'Active',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

-- ===========================================================
-- SAMPLE STUDENTS
-- ===========================================================
INSERT INTO students
(
    roll_no,
    admission_no,
    first_name,
    last_name,
    gender,
    dob,
    class,
    division,
    father_name,
    mother_name,
    parent_mobile,
    student_mobile,
    email,
    username,
    password,
    address,
    photo,
    admission_date
)

VALUES

(
    1,
    'ADM001',
    'Rahul',
    'Patil',
    'Male',
    '2005-01-10',
    'MCA-I',
    'A',
    'Ramesh Patil',
    'Sunita Patil',
    '9876543210',
    '9876543211',
    'rahul@gmail.com',
    'rahul101',
    '123456',
    'Kolhapur',
    'default.png',
    '2026-06-10'
),

(
    2,
    'ADM002',
    'Sneha',
    'Kale',
    'Female',
    '2005-04-20',
    'MCA-I',
    'A',
    'Mahesh Kale',
    'Anita Kale',
    '9876543222',
    '9876543223',
    'sneha@gmail.com',
    'sneha102',
    '123456',
    'Sangli',
    'default.png',
    '2026-06-10'
);
-- ===========================================================
-- TEACHERS TABLE
-- ===========================================================

CREATE TABLE teachers (

    id INT AUTO_INCREMENT PRIMARY KEY,

    teacher_id VARCHAR(30) UNIQUE NOT NULL,

    name VARCHAR(100) NOT NULL,

    gender ENUM('Male','Female','Other'),

    qualification VARCHAR(100),

    subject VARCHAR(100),

    experience INT,

    mobile VARCHAR(15),

    email VARCHAR(150) UNIQUE,

    username VARCHAR(100) UNIQUE NOT NULL,

    password VARCHAR(255) NOT NULL,

    address TEXT,

    photo VARCHAR(255),

    joining_date DATE,

    salary DECIMAL(10,2),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);
-- ===========================================================
-- SAMPLE TEACHER
-- ===========================================================

INSERT INTO teachers
(
teacher_id,
name,
gender,
qualification,
subject,
experience,
mobile,
email,
username,
password,
address,
photo,
joining_date,
salary
)

VALUES
(
'T001',
'Amit Kulkarni',
'Male',
'M.Tech',
'Python',
5,
'9999999999',
'amit@gmail.com',
'amit',
'amit123',
'Kolhapur',
'teacher.png',
'2026-06-01',
50000
);

-- ===========================================================
-- SUBJECTS TABLE
-- ===========================================================

CREATE TABLE subjects (

    id INT AUTO_INCREMENT PRIMARY KEY,

    subject_name VARCHAR(100) NOT NULL,

    subject_code VARCHAR(20) UNIQUE NOT NULL,

    class VARCHAR(30) NOT NULL

);

-- ===========================================================
-- SAMPLE SUBJECTS
-- ===========================================================

INSERT INTO subjects
(subject_name, subject_code, class)

VALUES

('Python Programming','PY101','MCA-I'),

('Database Management System','DBMS101','MCA-I'),

('Operating System','OS101','MCA-I'),

('Computer Networks','CN101','MCA-I'),

('Artificial Intelligence','AI101','MCA-I');

-- ===========================================================
-- ATTENDANCE TABLE
-- ===========================================================

CREATE TABLE attendance (

    id INT AUTO_INCREMENT PRIMARY KEY,

    student_id INT NOT NULL,

    attendance_date DATE NOT NULL,

    status ENUM('Present','Absent') NOT NULL,

    remarks VARCHAR(200),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_attendance_student
    FOREIGN KEY (student_id)
    REFERENCES students(id)
    ON DELETE CASCADE,

    UNIQUE(student_id, attendance_date)

);

-- ===========================================================
-- SAMPLE ATTENDANCE
-- ===========================================================

INSERT INTO attendance
(
student_id,
attendance_date,
status,
remarks
)

VALUES

(
1,
'2026-07-01',
'Present',
'On Time'
),

(
2,
'2026-07-01',
'Absent',
'Sick Leave'
);
-- ===========================================================
-- FEES TABLE
-- ===========================================================

CREATE TABLE fees (

    id INT AUTO_INCREMENT PRIMARY KEY,

    student_id INT NOT NULL,

    total_fees DECIMAL(10,2) NOT NULL,

    paid_amount DECIMAL(10,2) DEFAULT 0,

    balance DECIMAL(10,2) DEFAULT 0,

    payment_date DATE,

    payment_mode VARCHAR(50),

    remarks VARCHAR(255),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_fees_student
    FOREIGN KEY (student_id)
    REFERENCES students(id)
    ON DELETE CASCADE

);

-- ===========================================================
-- SAMPLE FEES
-- ===========================================================

INSERT INTO fees
(
student_id,
total_fees,
paid_amount,
balance,
payment_date,
payment_mode,
remarks
)

VALUES

(
1,
50000,
25000,
25000,
'2026-07-01',
'Online',
'First Installment'
),

(
2,
50000,
50000,
0,
'2026-07-01',
'Cash',
'Fees Completed'
);

-- ===========================================================
-- MARKS TABLE
-- ===========================================================

CREATE TABLE marks (

    id INT AUTO_INCREMENT PRIMARY KEY,

    student_id INT NOT NULL,

    subject VARCHAR(100) NOT NULL,

    exam_type VARCHAR(50) NOT NULL,

    max_marks INT NOT NULL,

    obtained_marks INT NOT NULL,

    grade VARCHAR(5),

    remarks VARCHAR(100),

    exam_date DATE,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_marks_student
    FOREIGN KEY (student_id)
    REFERENCES students(id)
    ON DELETE CASCADE

);

-- ===========================================================
-- SAMPLE MARKS
-- ===========================================================

INSERT INTO marks
(
student_id,
subject,
exam_type,
max_marks,
obtained_marks,
grade,
remarks,
exam_date
)

VALUES

(
1,
'Python Programming',
'Unit Test',
100,
90,
'A+',
'Excellent',
'2026-07-05'
),

(
2,
'Python Programming',
'Unit Test',
100,
75,
'B+',
'Good',
'2026-07-05'
);

-- ===========================================================
-- EXAMS TABLE
-- ===========================================================

CREATE TABLE exams (

    id INT AUTO_INCREMENT PRIMARY KEY,

    exam_name VARCHAR(100),

    class VARCHAR(30),

    subject VARCHAR(100),

    exam_date DATE,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

INSERT INTO exams
(
exam_name,
class,
subject,
exam_date
)

VALUES

(
'Unit Test 1',
'MCA-I',
'Python Programming',
'2026-07-05'
);

-- ===========================================================
-- RESULTS TABLE
-- ===========================================================

CREATE TABLE results (

    id INT AUTO_INCREMENT PRIMARY KEY,

    student_id INT,

    exam_id INT,

    marks INT,

    grade VARCHAR(10),

    remarks VARCHAR(200),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_result_student
    FOREIGN KEY(student_id)
    REFERENCES students(id)
    ON DELETE CASCADE,

    CONSTRAINT fk_result_exam
    FOREIGN KEY(exam_id)
    REFERENCES exams(id)
    ON DELETE CASCADE

);

INSERT INTO results
(
student_id,
exam_id,
marks,
grade,
remarks
)

VALUES

(
1,
1,
90,
'A+',
'Excellent Performance'
),

(
2,
1,
75,
'B+',
'Good Performance'
);

-- ===========================================================
-- NOTICE BOARD
-- ===========================================================

CREATE TABLE notices (

    id INT AUTO_INCREMENT PRIMARY KEY,

    title VARCHAR(200),

    description TEXT,

    notice_date DATE,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

INSERT INTO notices
(
title,
description,
notice_date
)

VALUES

(
'Welcome',
'Welcome to School Management System',
'2026-07-01'
);
-- ===========================================================
-- INDEXES
-- ===========================================================

CREATE INDEX idx_student_roll
ON students(roll_no);

CREATE INDEX idx_student_class
ON students(class);

CREATE INDEX idx_teacher_subject
ON teachers(subject);

CREATE INDEX idx_attendance_date
ON attendance(attendance_date);

CREATE INDEX idx_marks_subject
ON marks(subject);

CREATE INDEX idx_exam_class
ON exams(class);

-- ===========================================================
-- SAMPLE ATTENDANCE
-- ===========================================================

INSERT INTO attendance
(
student_id,
attendance_date,
status,
remarks
)

VALUES

(
1,
'2026-07-02',
'Present',
'On Time'
),

(
2,
'2026-07-02',
'Present',
'Present'
),

(
1,
'2026-07-03',
'Absent',
'Sick Leave'
),

(
2,
'2026-07-03',
'Present',
'Present'
);

-- ===========================================================
-- SAMPLE EXAM
-- ===========================================================

INSERT INTO exams
(
exam_name,
class,
subject,
exam_date
)

VALUES
(
'Semester 1',
'MCA-I',
'Database Management System',
'2026-08-15'
);

-- ===========================================================
-- SAMPLE RESULTS
-- ===========================================================

INSERT INTO results
(
student_id,
exam_id,
marks,
grade,
remarks
)

VALUES

(
1,
2,
88,
'A',
'Very Good'
),

(
2,
2,
81,
'A',
'Good'
);

-- ===========================================================
-- SAMPLE NOTICE
-- ===========================================================

INSERT INTO notices
(
title,
description,
notice_date
)

VALUES

(
'Holiday',
'College will remain closed on Independence Day.',
'2026-08-15'
),

(
'Exam Notice',
'Semester Examination will start from 20 August.',
'2026-08-10'
);

-- ===========================================================
-- DATABASE CREATED SUCCESSFULLY
-- ===========================================================

SELECT 'School Management System Database Created Successfully'
AS Message;
