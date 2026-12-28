# import Flask
from flask import Flask

# create a server
app = Flask(__name__)

@app.get('/')
def homepage():
    return "This is a homepage"

@app.post('/addlevel/<int:level>')
def add_moisture_level(level):
    print("moisture level : ", level)
    return f"{level} value of moisture is received !!!"


# run server
app.run(host='0.0.0.0', port=4000, debug=True)