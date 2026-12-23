# class
# - define the attributes (properties and member functions - methods)

# method
# - member function of a class
# - function defined inside a class
# - types based on use cases
#   - initializer
#     - same as constructor in other language
#     - in python, an initializer is a method named __init__
#     - used to initialize an object
#     - this method gets called automatically for every object
#   - de-initializer
#     - used to unninitializing an object
#     - gets called automatically when the object is about to get destoryed
#     - method name must be __del__
#   - setter or mutator
#   - getter or inspector
#   - facilitator
#     - method used to add a facility
#     - also known as utility method
# - types bases on how to use
#   - class method
#     - used by class without creating any object/instance
#   - instance method
#     - can be called by instance
#     - can NOT be called by class
#     - every instance method requires a paramerter (conventionally known as self)

# self
# - reference of the object of the class passed to the instance method(s)
# - similar to 'this' in other language
# - gets passed automatically, when a method is called on an object
# - conventionaly the first parameter of every instance method is named as self
# - self is NOT a keyword 
# - one can change the self to anything (which is NOT recommended)
#_______________________________________________________
# Create a class Person with above methods

class Person:
    # Initializer
    def __init__(self,Name:str,City:str,Age:int):
        self.name = Name
        self.city = City
        self.age = Age

    # Facilitator :
    def print_details(self):
        print(f"Name :{self.name}")
        print(f"City :{self.city}")
        print(f"Age : {self.age}")
        

    def __del__(self):
        print("Inside del")



p1 = Person("AAA","Pune",30)
p2 = Person("BBB","Mumbai",35)

p1.print_details()
p2.print_details()
    
p1.email = "AAA@gmail.com"

p2.phone_no = "1111111111"

print(f"p1 = {p1.__dict__}")
print(f"p2 = {p2.__dict__}")













