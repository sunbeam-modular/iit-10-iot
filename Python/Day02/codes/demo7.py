# local function
# - also known as nested or inner function
# - function declared inside another function
# - inner function can access all the members (local variables and parameters)
#   of the outer function and all global members
# - but the outer function can NOT access any member of local function

# global function
# - function declared outside any function
# - it can be accessed anywhere in the code
#________________________________________________
# Create a main(outer) function with inner function and variables
# check the scope 

def outer_fun():
    num = 10
    print("Outer function.")
    print(f"num in outer fun = {num}")  # 10
    def inner_fun():
        num = 25
        print("Inner function.")
        print(f"num in inner fun = {num}") #25
    inner_fun()
    print(f"num again in outer fun = {num}") #10


# outer_fun()



#____________________________________________________
# Create the outer function with the variables and 
# inner functions.Update the value of the outer function variable

def outer_fun():
    num = 10
    print("Outer function.")
    print(f"num in outer fun = {num}")  # 10
    def inner_fun():
        nonlocal num
        num = 25
        print("Inner function.")
        print(f"num in inner fun = {num}") #25
    inner_fun()
    print(f"num again in outer fun = {num}") #25

outer_fun()
