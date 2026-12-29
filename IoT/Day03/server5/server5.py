# using Flask class from flask module
from flask import Flask, request

from database import execute_query, execute_select_query

# create a server of Flask
srv = Flask(__name__)

@srv.get('/')
def homepage():
    return "IoT Application - Office Automation"

# Create    -- POST
@srv.post('/adddevice')
def add_device():
    id = request.form.get('id')
    name = request.form.get('name')
    type = request.form.get('type')
    location = request.form.get('location')

    query = f"insert into                           \
        devices(id, name, type, location)           \
        values(                                     \
        '{id}',                                     \
        '{name}',                                   \
        '{type}',                                   \
        '{location}'                                 \
    );"
    execute_query(query)

    return f"New device with id {id} is added successfully !!!"

# Retrieve  -- GET
@srv.get('/getdevices')
def get_devices():
    query = "select * from devices;"
    devices = execute_select_query(query)
    return f"List of Devices : {devices}"

# Update    -- PUT
@srv.put('/changestatus')
def change_status():
    id = request.form.get('id')
    query = f"select is_active from devices where id = {id};"
    status = execute_select_query(query)
    # print("status = ", status)
    
    if status[0][0] == 1:
        query = f"update devices SET is_active = FALSE where id = {id};"
    elif status[0][0] == 0:
        query = f"update devices SET is_active = TRUE where id = {id};"
    execute_query(query)
    
    return f"Status of Device with id {id} is changed !!!"

# Delete    -- DELETE
@srv.delete('/deletedevice')
def delete_device():
    id = request.form.get('id')
    
    query = f"delete from devices where id = {id};"
    execute_query(query)

    return f"Device with id {id} is deleted successfully !!!"

# run server continuously
if __name__ == '__main__':
    srv.run(host='0.0.0.0', port=4000, debug=True)