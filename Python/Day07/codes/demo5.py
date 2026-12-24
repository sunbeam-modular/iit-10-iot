# Delete a student 
#____________________________________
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
v_roll_no = int(input("Enter the roll no to delete the student :"))

# form a query to be executed
query = f"DELETE FROM students WHERE roll_no = {v_roll_no}"

# create a cursor to execute a query
c1 = connection.cursor()

# execute a query
c1.execute(query)

# commit your changes on mysql server
connection.commit()

print("Data deleted.")
# close the cursor

c1.close()

connection.close()

# close the connection with mysql server

