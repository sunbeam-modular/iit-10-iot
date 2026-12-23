# methods
# - initializer (__init__())
# - de-initializer (__del__())
# - facilitator
# - setter
#   - also known as mutator method
#   - used to update/modify a (private) memeber's value
#   - convention: set_ prefix is used to declare a setter
#   - implemented per property
#   - does validate the value before setting it to the member
# - getter
#   - also known as inspector method
#   - used to return value of a property
#   - convention: get_ prefix is used to declare a getter
#   - implemented per property


# Create a Person class, and add the below methods :
#   initializer,facilitator,getter,setter

class Person:
    def __init__(self,name,city,age):
        self.__name = name
        self.__city = city
        self.__age = age

    def print_details(self):
        print(f"Name : {self.__name}")
        print(f"city : {self.__city}")
        print(f"Age : {self.__age}")

    def set_age(self,age):
        if age > 0 and age < 90:
            self.__age = age
        else:
            print("Invalid Age.")

    def set_name(self,name):
            self.__name = name

    def set_city(self,city):
        self.__city = city

    def get_name(self):
         return self.__name
    
    def get_city(self):
         return self.__city
    
    def get_age(self):
         return self.__age


p1 = Person("AAA","Pune",30)
p1.print_details()

p2 = Person("BBB","Mumbai",40)
p2.print_details()

print("Update the age of p1 object:")

p1.set_age(35)

print(f"age of p1 after update :{p1.get_age()}")

    
