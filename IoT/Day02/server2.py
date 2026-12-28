# using flask to create a web server
from flask import Flask

# create a variable of Flask
server = Flask(__name__)

@server.get('/')
def homepage():
    return "<html><body><h1>This is a homepage</h1></body></html>"

@server.get('/welcome')
def welcome():
    return "<html><body><h1>This is a welcome page</h1></body></html>"

# run server continuosly 
server.run(host='0.0.0.0', port=4000)