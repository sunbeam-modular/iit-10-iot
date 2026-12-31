
#   server
#       |-- templates
#           |-- homepage.html
#       |-- server.py


from flask import Flask, render_template, request
import paho.mqtt.client as mqtt

from database import execute_select_query, execute_query

app = Flask(__name__)

publisher = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

@app.get('/')
def homepage():
    return render_template("homepage.html")

@app.get('/welcome')
def welcome():
    msg = "Home Automation"
    return render_template("welcome.html", message=msg)

@app.get('/devices')
def get_devices():
    query = "select * from devices;"
    devices = execute_select_query(query)
    #return render_template("welcome.html", message=devices)
    return render_template("table.html", message = devices)

@app.route('/temperature', methods = ['POST', 'GET'])
def add_temperature():
    temp = request.form.get('temp')
    location = request.form.get('loc')

    print("Temperature = ", temp, " Location = ", location)

    return render_template("form.html")

@app.route('/adddevice', methods = ['GET', 'POST'])
def add_device():
    if request.method == 'POST':
        id = request.form.get('id')
        name = request.form.get('name')
        type = request.form.get('type')
        location = request.form.get('loc')
        
        query = f"insert into devices(id, name, type, location) values('{id}', '{name}', '{type}', '{location}');"
        execute_query(query)

    return render_template("add_device.html")

@app.route('/led', methods = ['GET', 'POST'])
def led_control():
    action = request.form.get('action')
    print("action : ", action)

    publisher.connect(host='127.0.0.1')
    info = publisher.publish(topic='control/led', payload=action)
    info.wait_for_publish()
    publisher.disconnect()

    return render_template("led.html")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=4000, debug=True)




