# using flask to create a web server
from flask import Flask

# create a variable of Flask
server = Flask(__name__)

@server.get('/')
def homepage():
    return "This is a homepage"

@server.get('/welcome')
def welcome():
    return "This is a welcome page"

# run server continuosly 
server.run()