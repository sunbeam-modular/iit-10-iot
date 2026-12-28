# import Flask
from flask import Flask, request

# create a server
app = Flask(__name__)

@app.get('/')
def homepage():
    return "This is a homepage"

@app.post('/addlevel')
def add_moisture_level():
    id = request.form.get('id')
    level = request.form.get('level')
    print("sensor id : ", id)
    print("moisture level : ", level)
    return f"{level} value of moisture is received !!!"

@app.get('/getlevels')
def get_moisture_levels():
    levels = [1024, 1048, 1248, 2098, 2294]
    return f"levels = {levels}"

# run server
app.run(host='0.0.0.0', port=4000, debug=True)