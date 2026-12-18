# collections : List operations : pop(),remove(),clear()
# 
# pop() : 
# - by default removes the last element from the list.
# - returns the popped value
# - if the index is passed as a parameter, 
# - the value at that specific index is popped.

# remove() :
# - removes the value from the collection.
# - requires the actual value to be passed as a parameter.
# - does not return anything.


# clear() :
# - removes all the elements from the list, leaving the list empty.

#____________________________________________________
def fun1():
    list1 = [11,22,33,44,55]
    print(f"list1 = {list1}, len = {len(list1)}")
    print("-" * 80)

# by default the last value is popped
    list1.pop()
    print(f"list1 = {list1}, len = {len(list1)}")
    print("-" * 80)


    popped_value = list1.pop()
    print(f"list1 = {list1}, len = {len(list1)}") # len = 3
    print(f"popped value : {popped_value}") # 44
    print("-" * 80)

# pop the value at specific index.
    popped_value = list1.pop(1)
    print(f"list1 = {list1}, len = {len(list1)}") # len = 2
    print(f"popped value : {popped_value}") # 22
    print("-" * 80)


    # pop a value at 15th index
    # list1.pop(15)
    # IndexError: pop index out of range

# fun1()
#____________________________________________________________
# remove :
def fun2():
    cities = ["Pune","Mumbai","Delhi","karad"]
    print(f"Cities = {cities}")
    print("-" * 80)

# remove a specific value from the list
    cities.remove("Delhi")
    print(f"Cities after remove()= {cities}")
    print("-" * 80)
    
#fun2()
#___________________________________________________
def fun3():

    list1 = [11,22,33,44,55]
    print(f"List1 = {list1}")
    print("-" * 80)

# remove all values using clear
    list1.clear()
    print(f"List1 after clear() = {list1}") # empty list
    print("-" * 80)

# delete the collection object from memory using del
    print("Delete the list using del :")
    del list1
    # print(f"List1 after del  = {list1}") # error
    # UnboundLocalError: 
    # cannot access local variable 'list1' where it is not associated with a value



fun3()
    
