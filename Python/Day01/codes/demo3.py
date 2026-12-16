#_______________________________________________
#-python is dynamically typed language
#   - data type in python is inferred (decided by python)
#   - the same variable is allowed to receive any value 
# (could be different than its data type, in which case, the data type of var changes)
# Use the same variable num to accept different types of values.

num = 10

num = 1.5

num = True

num = "ABC"


#_____________________________________________________________
# type hinting :

num:int = 10


# :int is just a hint denoting that the num variable should
# hold the value of int type.
# if the variable holds some other value than int, it DOES NOT give ERROR.

num = "Sunbeam"
# allowed


#_____________________________________________________
# type conversion functions 
# int(): used to convert anything to int
# float(): used to convert anything to float
# str(): used to convert anything to a str
# bool(): used to convert anything to a bool
#_______________________________________________________________

# take a float variable
marks = 95.45
print(f"marks = {marks}, type = {type(marks)}") # float

# convert float to int
marks1 = int(marks)
print(f"marks1 = {marks1},type = {type(marks1)}") # int


# convert the float to a string
marks2 = str(marks)
print(f"marks2 = {marks2}, type = {type(marks2)}")


#______________________________________________________________
