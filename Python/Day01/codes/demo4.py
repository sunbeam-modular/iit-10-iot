# input()
# - accept input from user using input()
# - the user input is always returned as a string


# input function is used to accept the value from the user at runtime.
# it returns the value of string type. 


Name = input("Enter your name :")
print(f"Name = {Name}, type = {type(Name)}") # str


Age = input("Enter your age :")
print(f"Age = {Age}, type = {type(Age)}") # str


Age = int(input("Enter your age :"))
print(f"Age = {Age}, type = {type(Age)}") # int