# function
# - block of statements
# - use def keyword to define a function
# - types based on the #parameters
#   - parameterless
#   - parameterized
#___________________________________________________
# Empty function
def fun1():
    pass



# function call or function invocation
fun1()


#_______________________________________________________
# parameterless function definition
def fun2():
    print("Inside fun2 function.")
    print("Hi")
    print("Hello")
    print("Bye")



fun2()


# Empty parameterless function with docstring, using pass
def fun3():
    """
    This is an empty parameterless function.
    This function does nothing.
    """
    pass

print(f"Docstring of fun3 function is {fun3.__doc__}")
print(f"Docstring of the print function is {print.__doc__}")



# when we use __ as a prefix and a suffix, it is called as dunder properties
# __doc__ is called as dunder doc property.
 

#___________________________________________

