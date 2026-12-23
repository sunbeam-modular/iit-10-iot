# assocication
# - relationship between two classes to reuse the code
# - type: aggregation and composition

# aggregation (has-a)
# - loose coupling
# - weak relationship among the classes
# - different entities can live independently
# - e.g. Person has-a car

class Car:
    def __init__(self,model,company):
        self._model = model
        self._company = company


    def print_car_details(self):
        print(f"Car Model = {self._model}, Company = {self._company}")


class Person:
    def __init__(self,name:str,age:int,c1:Car):
        self._name = name
        self._age = age
        self._car = c1

    def print_person_Details(self):
        print(f"Name : {self._name}, Age : {self._age}")
        self._car.print_car_details()



car1 = Car("Scorpio","Mahindra")

# car1.print_car_details()

p1 = Person("AAA",30,car1)
p1.print_person_Details()



