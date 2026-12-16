# variable
# - memory (container) to store a value
# - variable data type are inferred (will be decided by python language)
# - types
#   - mutable: value can be changed
#   - immutable: value can NOT be changed (constant): does not support
# - rules for declaring variable
#   - can not use a keyword (reserved word by the language)
#   - can not start with number (e.g. 1name is invalid, instead use name1)
#   - can not use special characters like spaces, #, $ etc.
#   - initial value is mandatory

# data types
# - type of data stored in a variable (memory)
# - decided the amount of memory required to store the value
# - python is dynamically typed language
# - data type is inferred (automatically decided by python using the literal)
# - literal: constant value used to declare the variable
#   - integer literal: 100, 200, 400, 500
#   - float literal: 10.50, 12.45, 56.90
#   - boolean literal: True, False
#   - string literal: 'sunbeam', "sunbeam", """sunbeam""", '''sunbeam'''
# - types
#   - numeric data types: int, float, complex
#   - boolean: True or False
#_________________________________________________________
# variable declaration without initial value not allowed

# integer
#type is a pre-defined function used to specify the type of the variable

num = 10
print(f"num = {num}, type = {type(num)}")
#       num = 10,    type = int


# float
fnum = 1.5
print(f"fnum = {fnum}, type = {type(fnum)}")



# complex type
# - contains real (10) and imaginary (5j)
cnum = 5 + 2j
print(f"cnum = {cnum}, type = {type(cnum)}")



# str declaration using double quotes
# can store single line string
str1 = "Sunbeam"
print(f"str1 = {str1}, type = {type(str1)}")


# str declaration using single quotes
# can store single line string
str2 = 'Sunbeam'
print(f"str2 = {str2}, type = {type(str2)}")





#_____________________________________________________________
# str declaration using triple double quotes
office_address = """Sunbeam Info,
Hinjewadi Phase II
Pune"""

print(f"Office Address = {office_address}, type = {type(office_address)}")


#____________________________________________________________
# str declaration using triple single quotes
home_address = '''dynasty E-903,
wakad, pune'''
print(f"Home Address = {home_address},type = {type(home_address)}")



#________________________________________________________
# bool
Can_vote = True
print(f"Can_vote = {Can_vote}, type = {type(Can_vote)}")

flag = False
print(f"Flag = {flag}, type = {type(flag)}")



#____________________________________________________
# None
n1 = None
print(f"n1 = {n1}, type = {type(n1)}")


#________________________________________________________________
# CONSTANT :
# If we want to assign a CONSTANT value to a variable,
# it is recommended that the variable should be in capital.

# There is no special keyword available to make a value as CONSTANT.
# If any variable is in uppercase, it is expected to be a constant
# variable and hence, we should avoid updating the value of such variables


PI = 3.14




