# Update a student 
#_____________________________________________________
# import mysql connector
import mysql.connector

# establish connection with mysql server
connection = mysql.connector.connect(
    host = "localhost",
    port = 3306,
    user = "root",
    password = "manager",
    database = "mydb"
)

# Fetch the input from the user
v_roll_no = int(input("Enter the roll_no to update the row :"))
v_email = input("Enter the new email :")


# form a query to be executed

q1 = f"update students set email = '{v_email}' where roll_no = {v_roll_no};"

# create a cursor to execute a query
c1 = connection.cursor()

# execute a query
c1.execute(q1)

# commit your changes on mysql server
connection.commit()

print("Data updated.")
# close the cursor
c1.close()


# close the connection with mysql server
connection.close()

