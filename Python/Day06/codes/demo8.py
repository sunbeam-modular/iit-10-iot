# inheritance : 
# - way to reuse attributes of one class by creating subclass/derived class
# - also known as is-a relation

# Person is a base class of Student
# Person is a super class of Student
# Person is a parent class of Student


# Student is-a derived from class Person
# Student is-a subclass of Person
# Student is-a child class of Person
# Student class has all the properties of Person class
# protected members (properties and methods)
# - can be accessed inside the class in which they are declared and 
#   - all the child classes
# - use single underscore (_) prefix

#____________________________________________________
# Single Inheritance 

class Person:
    def __init__(self,name:str,city:str,age:int):
        self._name = name
        self._city = city
        self ._age = age


    def print_person_Details(self):
        print(f"Name : {self._name}")
        print(f"City : {self._city}")
        print(f"Age : {self._age}")



class Student(Person):
    def __init__(self,name,city,age,roll_no,marks):
        super().__init__(name,city,age)
        self._roll_no = roll_no
        self._marks = marks

    
    def print_student_details(self):
        super().print_person_Details()
       # Person.print_person_Details()
        print(f"Rollno = {self._roll_no}")
        print(f"Marks = {self._marks}")



p1 = Person("AAA","Pune",18)

p1.print_person_Details()        

s1 = Student("AAA","Pune",18,1,90)
s1.print_student_details()

print(f"BAse class of student s1 = {Student.__base__}")
