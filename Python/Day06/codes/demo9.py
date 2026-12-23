# multi-level inheritance
# - one derived class is inherited from a base class
# - the derived class further creates a child class
# Person -> Employee -> Manager
#______________________________________________________

class Person:
    def __init__(self,name:str,city:str,age:int):
        self._name = name
        self._city = city
        self ._age = age


    def print_person_Details(self):
        print(f"Name : {self._name}")
        print(f"City : {self._city}")
        print(f"Age : {self._age}")



class Employee(Person):
    def __init__(self,name,city,age,employee_id):
        super().__init__(name,city,age)
        self._employee_id = employee_id


    def print_emp_details(self):
        super().print_person_Details()
        print(f"Emp no = {self._employee_id}")


class Manager(Employee):
    def __init__(self,name,city,age,employee_id,dept_name):
        super().__init__(name,city,age,employee_id)
        self._dept_name = dept_name



    def print_manager_details(self):
        super().print_emp_details()
        print(f"dept name : {self._dept_name}")



m1 = Manager("ABC","Pune",35,111,"Training")
m1.print_manager_details()

