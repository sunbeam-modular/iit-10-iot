# scope
# - local scope
#   - variable declared inside a function
#   - variable is NOT accessible outside the function
# - global scope
#   - variable declared outside any function
#   - can be accessible anywhere in the file (inside or outside any function)


gnum = 25

def fun1(p1):
    print("Inside fun1 function.")
    print(f"p1 = {p1}, type = {type(p1)}")
    num = 10
    global gnum
    gnum = 50
    print(f"num = {num}")
    print(f"gnum inside fun1 = {gnum}") # 50


fun1(12.34)
# print(f"num = {num}")  # out of scope
# print(f"p1 = {p1}") # out of scope
print(f"gnum outside fun1 = {gnum}") # 50





