-- To clear the screen on mysql : \! cls

-- create a new database
CREATE DATABASE mydb;

SHOW databases;

-- select the database to perform all operations
USE mydb;

SHOW tables;

-- create a students table to store all related information
-- roll_no,name,email,course
CREATE TABLE students
(
    roll_no INT,
    name VARCHAR(20),
    email VARCHAR(20),
    course VARCHAR(20)
);


-- CREATE ROW: insert a row in students table

INSERT INTO students VALUES(1,'AAA','AAA@gmail.com','ENTC');
INSERT INTO students VALUES(2,'BBB','BBB@sunbeam.com','IT');
INSERT INTO students VALUES(3,'CCC','CCC@yahoo.com','AI');
INSERT INTO students VALUES(4,'DDD','DDD@gmail.com','ENTC');
INSERT INTO students VALUES(5,'EEE','EEE@gmail.com','IT');


-- READ: select all students
SELECT * FROM students;

-- UPDATE: update student email
UPDATE students 
SET email = 'DDD@sunbeam.com'
WHERE roll_no = 4;


-- DELETE: delete a row
DELETE FROM students
WHERE roll_no = 5;


-- * To install mysql connector for python in vs code
    --   pip install mysql-connector-python