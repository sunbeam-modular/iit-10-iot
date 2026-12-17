#__________________________________________________
# function calling convention
# - how the parameters will receive the values
# - python follows pascal calling convetion (left to right)

# passing arguments
# - indexed arguments
#   - the arguments are passed by following the index positions
#   - order of arguments matters a lot
# - named arguments
#   - the arguments can be passed along with their respective parameter names
#   - order of arguments does not matter as long as the arguments have the right parameter names
#________________________________________________________
def fun1(p1:int,p2:int,p3:int):
    print(f"p1 = {p1}, p2 = {p2}, p3 = {p3}")



# fun1(10,20,30)

# fun1(20,10,30)

# calling a function by passing the arguments using index positions
# the values will be assigned to the parameters from left to right





#_________________________________________________________________
# calling a function by passing the arguments using parameter names

def fun2(p1,p2,p3):
    print(f"p1 = {p1}, p2 = {p2}, p3 = {p3}")


fun2(p2=20,p1=10,p3=30)
fun2(p3=30,p2=20,p1=10)


fun2(10,p3=30,p2=20)

# calling a function with both indexed as well as the named arguments
# note: the indexed arguments must appear first


#______________________________________________________
