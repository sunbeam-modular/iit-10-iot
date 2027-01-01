
from flask import Flask, request

app = Flask(__name__)

@app.get('/')
def homepage():
    return "IoT Application - Homepage"

@app.get('/ldr/<int:value>')
def add_ldrValue(value):
    print("LDR value = ", value)

    return f"{value} is recieved"

@app.post('/dht11')
def add_dht11Value():
    temp = request.get_json().get('temperature')
    humidity = request.get_json().get('humidity')

    print("Temperature = ", temp, " Humidity = ", humidity);

    return "DHT11 reading is received"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=4000, debug=True)
