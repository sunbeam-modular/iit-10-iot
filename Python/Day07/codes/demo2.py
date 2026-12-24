# error 
# - types
#   - static/syntactic/compile time
#     - errors which are observed at the time of compilation
#     - if such errors are observed, the code can NOT be compiled
#     - e.g. indentation error
#   - dynamic or run time errors
#     - errors which are observed at the time of execution
#     - types
#       - errors
#         - can not handle them
#         - if such error is observed, the application crashes
#         - e.g. bad sector on the disk, not having enough memory to run the code
#       - exceptions
#         - errors which can be handled
#         - if such error is observed, by default the application crashes
#         - but such errors can be handled to avoid the application crash

# exception handling
# - the dynamic errors can be handled to avoid the application crash
# - blocks (group of statements)
#   - try:
#     - statement(s) where the application may observe an exception
#   - except:
#     - this block will be called when an exception is observed
#     - the application would not crash
#     - at least one except block must be present below the try block
#     - types
#       - specific except block
#         - the except block gets called only for certain type of exception
#         - zero or more specific blocks can be implemented
#       - generic except block
#         - the except block get called for any type of exception
#         - must be present at the end of except block list
#         - if specific except block is present, the generic except block 
#           is optional
#         - but if specific except block is NOT present, this is mandatory
#         - only one generic except block is permitted
#   - else:
#     - this block will be called when there is no exception observed
#     - can be implemented optionally to increase readability of the program
#   - finally:
#     - this block gets called every time irrespective of exception being raised
#____________________________________________________
# Take an input from the user as name and age.
# Try entering the age as char.

def fun1():
    try:
        name = input("Enter your name :")
        age = int(input("Enter your age :"))
    except ValueError:
        print("Error Occured. Please enter a valid number.")
    else:
        print(f"Name = {name}, Age = {age}")
    finally:
        print("Inside finally block. This block is executed in every case.")

# fun1()



#________________________________________________
def fun2():
    # list of numbers : print the value out of index
    list1 = [11,22,33,44,55]
    try:
        print(f"list1[0] = {list1[0]}")
        print(f"list1[5] = {list1[5]}")
    except IndexError:
        print(f"Invalid Index.")

#fun2()


#__________________________________________________

# Open the file that does not exist :
# accept the input from the user and read data from the file :
def fun3():
    try:
        name = input("Enter your name :")
        age = int(input("Enter your age :"))

        print(f"Name = {name}, Age = {age}")

        f1 = open("yourfile.txt","r")
        
        n1 = int(input("Enter n1  :"))
        n2 = int(input("Enter n2 :"))

        res = n1 / n2

    except FileNotFoundError:
        print("File Not Found.")

    except:   # generic except block
        print("Some Error Occured.")


fun3()
