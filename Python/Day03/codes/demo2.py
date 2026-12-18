# collections : List operations : append(), extend(), insert()
# append : add one element at the end of the list
# extend : add all elements of a list to another list
# insert : insert an element at the defined index

#________________________________________________
def fun1():
    # list of numbers
    list1 = [11,22,33,44,55]
    print(f"list1 = {list1}")
    print("-" * 80)

# append a value  in the list
    list1.append(66)
    print(f"List after append : {list1}")
    print("-" * 80)

# append a value  in the list
    list1.append(100)
    print(f"List after append : {list1}")
    print("-" * 80)

# append multiple values at the end of the collection
    list1.append([77,88,99])
    print(f"List after append : {list1}")
    print(f"len = {len(list1)}")
    print("-" * 80)


# to insert multiple values we can use the extend function

    list2 = [10,20,30,40,50]
    print(f"list2 = {list2}")
    list2.extend([60,70,80])
    print(f"List2 after extend : {list2}")
    print(f"len = {len(list2)}")
    print("-" * 80)


# fun1()
#__________________________________________

def fun2():
    list1 = [10,20,30,40,50]

    print(f"list1 = {list1}")
    # insert a value 15 between 10 and 20
    list1.insert(1,15)
    print("-" * 80)
    print(f"After insert :{list1}") # 10 15 20 30 40 50
 
# insert a value 25 between 20 and 30
    list1.insert(3,25)
    print("-" * 80)
    print(f"After insert :{list1}") # 10 15 20 25 30 40 50

# insert a value 35 between 30 and 40
    list1.insert(5,35)
    print("-" * 80)
    print(f"After insert :{list1}") # 10 15 20 25 30 35 40 50


fun2()
