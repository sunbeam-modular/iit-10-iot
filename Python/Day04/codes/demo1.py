# tuple
# - immutable ordered collection of similar or dissmilar values
# - once created, it can NOT be changed
# - uses () or nothing
# - immutable collection is always faster than mutable collection
# - prefer tuple over list
# - does NOT support following methods
#   - sort(), reverse(), pop(), remove(), append(), extend(),insert()
# - following methods are spported
#   - index(), count()
#   - duplicate values are allowed
#__________________________________________________
# function to create a tuple with multiple values.
def fun1():
    # tuple with multiple values :

    tp1 = (10,20,30,40,50)
    print(f"tp1 = {tp1}, type = {type(tp1)}")
    
    #tuple with one value
    l1 = [10]
    print(f"l1 = {l1}, type = {type(l1)}")

    tp2 = (10)
    print(f"tp2 = {tp2}, type = {type(tp2)}")

    tp3 = (10,)
    print(f"tp3 = {tp3}, type = {type(tp3)}")
    
    # empty tuple :

    empty_list = []
    print(f"empty_list = {empty_list}, type = {type(empty_list)}")

    empty_tuple = ()
    print(f"empty_tuple = {empty_tuple}, type = {type(empty_tuple)}")

    
# fun1()

#____________________________________________
#functions supported in tuple : index , count same as list

def fun2():
    tp1 = (11,12,14,16,11,16,15,11,10,9,12,14,16,11,10)

    print(f"t1p = {tp1}")
    print(f"Count of 11 in the tuple : {tp1.count(11)}") # 4
    print(f"11 at index = {tp1.index(11)}") # 0
    print(f"11 at index = {tp1.index(11,1)}") # 4
    print(f"11 at index = {tp1.index(11,5)}") # 7
    print(f"11 at index = {tp1.index(11,8)}")

    
# fun2()

#___________________________________________
# tuple packing : 
# creating a tuple using collection of values without parenthesis
def fun3():
    tp1 = (11,22,33,44,55)

    tp2 = 11,22,33,44,55   # tuple packing

   
#tuple unpacking : 
# getting all the values from a tuple into separate variables
    n1 = tp2[0]
    n2 = tp2[1]
    n3 = tp2[2]
    n4 = tp2[3]
    n5 = tp2[4]


   
# tuple packing and unpacking together
    v1,v2,v3 = 10,20,30    

# first the tuple is created/packed with values
# then in next step, the values are broken/unpacked into 3 variables


#______________________________________________________________
# function to swap the values
def fun4():
   # n1 = 10
   # n2 = 20 

    # temp = n1
    # n1 = n2
    # n2 = temp

    n1,n2 = 10,20
    print(f"Before swap : n1 : {n1}, n2 : {n2}")
    
    n1,n2 = n2,n1
    print(f"After swap : n1 : {n1}, n2 : {n2}")

    #internally first the right hand values n2,n1 are packed in a tuple.
    # Then in next step, the tuple is unpacked into the left hand variables
    # n1 and n2, storing the right hand values 20 and 10 into it.

fun4()
#___________________________________________________
# tuple unpacking into less variables compared to values in the tuple.

def fun5():
    tp1 = 11,22,33,44,55,66

   # v1,v2,v3 = tp1
    # ValueError: too many values to unpack (expected 3)

    v1, *v2 = tp1

    # * DOES NOT mean Pointer
    # * means remaining values are stored in that v2 variable
    print(f"v1 = {v1}, v2 = {v2}")
    # v1 = 11
    # v2 = 22,33,44,55,66
    

    *n1,n2 = tp1
    print(f"n1 = {n1}, n2 = {n2}")
    # n1 = 11,22,33,44,55
    # n2 = 66

    x1,*x2,x3 = tp1
    print(f"x1 = {x1}, x2 = {x2}, x3 = {x3}")
    # x1 = 11
    # x2 = 22,33,44,55
    # x3 = 66

# tuple is unpacked and the remaining values are stored in a form of list.

fun5()


#__________________________________________________________