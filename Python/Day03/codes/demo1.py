# Collections : List, tuple, set, dictionary.
#  List : 
# - Collection of sequenced similar or dissimilar values(order of elements is preserved)
# - Mutable(can be changed)
# - Allows us to work with multiple values at a time.
# - Created by placing multiple values inside a [] brackets separated by comma
# - allows duplicate values 
#_______________________________________________

def fun1():
# create an empty list using []
    list1 = []
    print(f"list1 = {list1}, type = {type(list1)}")

# create an empty list using list() function
    list2 = list()
    print(f"list2 = {list2}, type = {type(list2)}")

# list with integer values
    list3 = [11,22,33,44,55]
    print(f"list3 = {list3}, type = {type(list3)}")

    
# list with float values
    list4 = [11.2,22.3,33.4,44.5]
    print(f"list4 = {list4}, type = {type(list4)}")


# list with string values
    list5 = ["DAC","DMC","DBDA","DITISS","DESD"]
    print(f"list5 = {list5}, type = {type(list5)}")


# list with mixed typed values
    list6 = [10,"Sunbeam",True,12.3,10+5j]
    print(f"list6 = {list6}, type = {type(list6)}")

# fun1()

#__________________________________________________
def fun2():
# Take a list collection
    list1 = [11,22,33,44,55]

# get the length/size of collection
    print(f"list1 = {list1}, type = {type(list1)}, len = {len(list1)}")

# iterate over the list of numbers using loop :
    for i in range(0,5):
        print(f"{list1[i]}")

    print("-" * 80)

# iterate over the list of numbers using for loop and range with len() :
    print("for loop using len function :")
    for i in range(0,len(list1)):
        print(f"{list1[i]}")

    print("-" * 80)


# Iterate over the list using just the name of the list in for loop

    print("for loop using the list name directly :")
    for num in list1:
        print(f"{num}")
    print("-" * 80)


# print value at specific index :
    print(f"Value at index 3 : {list1[3]}") # 44
    print("-" * 80)


# change the value at specific index of list_of_numbers collection
    print("Change value at index 3:")
    list1[3] = 75

    print(f"Updated list : {list1}")

# fun2()

#_____________________________________________________________
# iterate over the list of strings
def fun3():
    cities = ["Pune","Karad","Mumbai","Kolhapur"]

    print("Cities :")
    for city in cities:
        print(f"{city}")

fun3()




#______________________________________________________
