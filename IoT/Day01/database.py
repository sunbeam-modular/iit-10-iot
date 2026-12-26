
# using mysql connector
import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host = "127.0.0.1",
        port = 3306,
        database = "myiotapp",
        user = "root",
        password = "root"
    )
    return connection

def execute_select_query(query):
    # create a connection with mysql server
    connection = get_connection()

    # create a cursor to execute a query
    cursor = connection.cursor()

    # excute a query using cursor
    cursor.execute(query)

    # get data from cursor
    data = cursor.fetchall()

    # close the cursor
    cursor.close()

    # close the connection 
    connection.close()

    # return fetched data
    return data

def execute_query(query):
    # create a connection with mysql server
    connection = get_connection()

    # create a cursor to execute a query
    cursor = connection.cursor()

    # excute a query using cursor
    cursor.execute(query)

    # commit your changes into database server
    connection.commit()

    # close the cursor
    cursor.close()

    # close the connection 
    connection.close()
