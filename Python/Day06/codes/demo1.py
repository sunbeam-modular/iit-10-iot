# procedure oriented programming
# - the focus is on the procedures (functions)
# - the data will be passed argument to the function
# - issues
#   - data and operations to be performed are separate entities
#__________________________________________________________
# object oriented programming
# - the focus is on the data
# - the operations to be performed on the data will stay together with data
# - such a unit which has the data and functions together is called as a class

# pass: keyword used to pass the control of execution to the next statement

# class
# - an entity which units the data and member functions together
# - blueprint/template/structure/(set of instructions)/way to create an object/instance
# - python uses a class keyword to create a class
# - used to create one or more objects or instances
# - naming convention: first letter of class is always upper case
# - e.g. blueprint to build a home

# object
# - is also known as an instance
# - is a collection of properties (data) and methods (member functions)
# - attribute of an object is either a property or a method
# - can be created by followind all the instructions provided a class
# - python does NOT have 'new' keyword to create an object
# - every object will have a unique memory address
# - object is allowed to get a new attribute dynamically
# - has two basic characteristics
#   - identity: unique memory address
#   - state: the values stored in the object at a given time
# - e.g. a physical home built following the plan 

# convention
# - in python, __ as prefix and suffix is known as dunder
# - the dunder naming convention is reserved for system
# - only system methods/functions/attributes can use this convention
# - e.g. dunder dict => __dict__

#____________________________________________________________
# Create an empty class named person
class Person:
    """ This is an empty class."""
    pass



# create an object using Person class
# person1 is a reference to an object created using Person class
p1 = Person()

#check the value and type of person1 
print(f"p1 = {p1}, type = {type(p1)}")


# get the data stored in the object in the form of dunder dict
print(f"Values inside p1 object : {p1.__dict__}")

# add an attribute to an object
setattr(p1,"Name","AAA")
setattr(p1,"City","Pune")
setattr(p1,"Age",30)

print(f"Values inside p1 object after setattr: {p1.__dict__}")

# create another object using Person class
# person2 is a reference to an object created using Person class
p2 = Person()

setattr(p2,"Name","BBB")
setattr(p2,"Phone_no","111111111")
setattr(p2,"Email","BBB@gmail.com")


# get the data stored in the object

print(f"Values inside p2 : {p2.__dict__}")

# add an attribute to an object

p1.email = "AAA@gmail.com"

print(f"p1 after adding email :{p1.__dict__}")

