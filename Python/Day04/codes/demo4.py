# python is a functional programming language :
#  - function is considered as first class citizen
#       - function is created as a variable of type function class
#  - function is called as an argument to another function


#__________________________________________________
# create a simple function with a  variable and an inner function
# check the type of inner function
def outer_fun():
    num = 10
    print(f"num = {num}, type = {type(num)}")

    def inner_fun():
        print(f"inner_fun = {inner_fun}, type = {type(inner_fun)}")

    inner_fun()

# outer_fun()



#______________________________________________
# create a function with a variable, 
# assign that variable to another variable
# check the values of both variables

def outer_fun():
    num1 = 10
    print(f"num1 = {num1}, type = {type(num1)}")

    num2 = num1
    print(f"num2 = {num2}, type = {type(num2)}")

    # create an inner function:
    def inner_fun():
        print("Inside inner fun.")
        print(f"inner_fun = {inner_fun}, type = {type(inner_fun)}")

    # copy reference of one function into another function
    inner_fun2 = inner_fun


    inner_fun()
    inner_fun2()


#outer_fun()





#______________________________________________
# function passed in another function as parameter :

# create a simple function1
def fun1():
    print("Inside fun1()")

# Create a simple function2 with one parameter(check the value and type inside the function)
def fun2(p1):
    print("Inside fun2()")
    print(f"p1 : {p1}, type : {type(p1)}")



# call the function2 with any type of paramters(int, string):

var = 10
fun2(var)
fun2("Test")
fun2(True)
fun2("Sunbeam")

# Try calling the function2 by passing function1 as parameter.
fun2(fun1)

#______________________________________________________
#create an add() and subtract() functions with 2 parameters

def add(p1,p2):
    print(f"Addition : {p1} + {p2} = {p1+p2}")

def subtract(p1,p2):
    print(f"Subtraction : {p1} - {p2} = {p1-p2}")


# create an execute_fun() with 1 parameter

def execute_fun(p1):
    print("Inside execute :")
    p1(20,10)

# call the execute_fun() with add and subtract respectively

execute_fun(add)
execute_fun(subtract)

# execute_fun is a higher order function:
# When we can pass one function into another as a parameter, the fun is called
# higher order function




