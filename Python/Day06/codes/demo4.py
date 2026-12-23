# access modifiers
# - python DOES NOT support modifier keywords like public/protected/private
# - instead, python uses conventions for them
# - conventions for members (properties and methods)
#   - public member
#     - member which can be accessed outside the class
#     - no underscore (_) prefix is used to declare a public member
#   - protected member
#     - member which can be accessed inside the current class and all child classes
#     - single underscore (_) prefix is used to declare a member as protected
#   - private member
#     - member which can be accessed only witin the class
#     - use double underscore (__) prefix to declare the member as private
#   - system member
#     - DO NOT USE THIS FOR USER DEFINED MEMBERS
#     - double underscore (__) as prefix as well as suffix
#__________________________________________________________

#Create a person class with name,city and age :
# Try to modify the age outside the class. 

class Person:
    def __init__(self,name,city,age):
        self.__name = name
        self.__city = city
        self.__age = age

    def print_details(self):
        print(f"Name : {self.__name}")
        print(f"City : {self.__city}")
        print(f"Age : {self.__age}")


p1 = Person("AAA","Pune",30)
p1.print_details()
print("After updating the age :")

print(f"Age : {p1.__age}")
p1.print_details()

