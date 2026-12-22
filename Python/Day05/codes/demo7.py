# importing modules
# - import statement may appear anywhere in the code before its use
# - import a module
#   - do not use the extension while importing the module
#   - while accessing the members of the module, use the module name
# - import a module with an alias
#   - alias a temporary variable created inside the program to refer the imported module
#   - access the members using alias
# - import required entities from a module
#   - access the entity using the original name of the entity
# - import required entities from a module with an alias

# Module :
# - a file with .py or .pyc extention which has a python code.
# - Collection of different entities: variables, constants, functions etc
# - types :
#   - system modules 
#   - custom or user defined modules

#___________________________________________________________
# function to import the module and invoke the functions 
def fun1():
    import math_ops
    math_ops.add(20,10)
    math_ops.subtract(30,14)


#________________________________________________________
#import the module and invoke the functions using alias(another smaller name given to file)
def fun2():
    import math_ops as mo
    mo.add(20,10)
    mo.subtract(30,14)

#______________________________________________________
#import only specific function from the module
    
def fun3():
    from math_ops import add
    add(30,10)


#______________________________________________
#import specific function with alias if local fun with same name appears 


def fun4():
    def add(p1,p2):
        print(f"{p1} + {p2} = {p1+p2}")

    from math_ops import add as mo_add
    add(30,10)
    mo_add(30,10)

