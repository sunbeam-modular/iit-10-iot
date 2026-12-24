# Retrieve the student info
#______________________________________
# import mysql connector
import mysql.connector


# establish connection with mysql server
connection = mysql.connector.connect(
    host = "127.0.0.1",
    port = 3306,
    user = "root",
    password = "manager",
    database = "mydb"
)

# form a query to be executed in mysql
query = f"SELECT * FROM students"

# create cursor to execute query
c1 = connection.cursor()

# execute qeury with cursor
c1.execute(query)

# get required data from cursor
students = c1.fetchall()

# print students data

# print(f"Students = {students}")


print("Student Data :")
#for s1 in students:
#    print(s1)


# tuple unpacking
for roll_no,name,email,course in students:
    print(f"rollno = {roll_no}, name = {name}, email = {email},course = {course}")
    
# close the cursor
c1.close()

# close connection with mysql server
connection.close()