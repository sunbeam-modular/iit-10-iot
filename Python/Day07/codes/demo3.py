# Create a student 
#_______________________________________________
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

# Fetch the input from the user
roll_no = int(input("Enter the roll no :"))
name = input("Enter the name :")
email = input("Enter the email :")
course = input("Enter the course :")


# form a query to be executed
query = f"INSERT INTO students VALUES({roll_no},'{name}','{email}','{course}');"

# create a cursor to execute a query
c1 = connection.cursor()

# execute a query
c1.execute(query)


# commit your changes on mysql server
connection.commit()

print(f"Data written")

# close the cursor
c1.close()

# close the connection with mysql server
c1.close()

