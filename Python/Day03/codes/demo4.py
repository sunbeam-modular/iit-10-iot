# collection continued : list functions
# count(),index(),reverse(),copy(),sort()

# count() :
# - returns the count of the specific value present in the list.

# index() :
# - returns the index position of an element
# - by default it returns the first index at which the element is found.
# - accepts 2 parameters :
#      - param 1 : value to search
#      - param 2 : index from where to search (by default it is 0)

# sort() :
# - sort the list in ascending order by default.
# - Modifies the original collection.
# - better to create a copy of the list.

#______________________________________________________
# count() :
def fun1():
    list1 = [10,15,12,13,10,11,13,12,10,14,15,18,10,12,13,15,18]

    print(f"List1 = {list1}")
    print("-" * 80)

    print(f"count of 10 in the list = {list1.count(10)}")
    print(f"count of 12 in the list = {list1.count(12)}")


# fun1()

#__________________________________________________________
#index()
def fun2():
    list1 = [12,15,10,13,10,11,13,12,10,14,15,18,10,12,13,15,18]
    print(f"list1 = {list1}")
    print(f"Value 10 is at index = {list1.index(10)}") 
    # by default it starts comparing the value 10 from index 0.
    # it found the first value of 10 at index 2

    print(f"Value 10 is at index = {list1.index(10,3)}")
    print(f"Value 10 is at index = {list1.index(10,5)}")
    print(f"Value 10 is at index = {list1.index(10,9)}")


# fun2()

#___________________________________________
#reverse 
def fun3():
    list1 = [11,22,33,44,55]
    print(f"List1 = {list1}")
    print("-" * 80)

    list1.reverse()
    print(f"List1 after reverse = {list1}")
    print("-" * 80)


# fun3()

#__________________________________________________
#copy
def fun4():
    list1 = [11,22,33,44,55]

    print(f"list1 = {list1}")
    print("-" * 80)

    copy_list1 = list1.copy()
    print(f"copy of list1 = {copy_list1}")
    print("-" * 80)

    copy_list1.reverse()

    print(f"After REverse on copy :")
    print(f"list1 = {list1}")
    print(f"copy of list1 = {copy_list1}")


# fun4()


#_____________________________________________
#sort
def fun5():
    list1 = [12,8,11,4,10,9,15]

    print(f"list1 = {list1}")
    print("-" * 80)
    list1.sort()
    print("List after sort :")
    print(f"list1 = {list1}")
    print("-" * 80)


# fun5()
#_______________________________________________
# sort in descending order
def fun6():
    list1 = [12,8,11,4,10,9,15]

    print(f"list1 = {list1}")
    print("-" * 80)
    list1.sort(reverse=True)
    print("List after sort :")
    print(f"list1 = {list1}")
    print("-" * 80)


fun6()


# reverse and sort are the operations that are performed on the original collection
# to maintain the original list, create a copy of that collection and perform
# the operation on the copy. 