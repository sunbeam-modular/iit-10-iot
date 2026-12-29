# using Flask class from flask module
from flask import Flask, request, jsonify

from database import execute_query, execute_select_query

# create a server of Flask
srv = Flask(__name__)

@srv.get('/')
def homepage():
    return "IoT Application - Office Automation"

@srv.route('/sensor', methods=['GET', 'POST', 'PUT', 'DELETE'])
def sensor_readings():
    # GET method - return all sensor readings
    if request.method == 'GET':
        query = "select * from sensor_readings;"
        readings = execute_select_query(query)
        extra_msg = f"{readings}"
    # POST method - add sensor reading into table
    elif request.method == 'POST': 
        device_id = request.get_json().get('device_id')
        value = request.get_json().get('value')
        query = f"insert into sensor_readings(device_id, value) values('{device_id}', {value});"
        execute_query(query)
        extra_msg = "Readings is added into table !!!"
    # PUT method - update the existing record
    elif request.method == 'PUT':
        extra_msg = "Reading is updated !!!"
    # DELETE method - delete records for give device id
    elif request.method == 'DELETE':
        device_id = request.get_json().get('device_id')
        query = f"delete from sensor_readings where device_id = {device_id};"
        execute_query(query)
        extra_msg = "Readings for device are deleted !!!"

    custom_response = {
        "Response Code": 200,
        "Response msg": "OK",
        "extra msg": extra_msg
    }

    return jsonify(custom_response)


# run server continuously
if __name__ == '__main__':
    srv.run(host='0.0.0.0', port=4000, debug=True)