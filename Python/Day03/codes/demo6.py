
# range function using for loop
# generate a list collection of sequential values using range()
# para 1 : start pos (default is 0)
# para 2 : stop pos (stop value is excluded from the range)
# para 3 : step count (default is 1)

#_______________________________________
# write a function to create the list and print using the for loop
def fun1():
    list1 = [11,22,33,44,55,66,77,88,99]

    print("Loop using the range function: ")

    for i in range(0,len(list1)):
        print(f"{list1[i]}")

    print("-" * 80)

    print("Loop using the list directly : ")
    for num in list1:
        print(f"{num}")

# fun1()

#_________________________________________________
# function for slicing
# list slicing : getting a sequential portion of collection
# using range in the loop

def fun2():
    list1 = [11,22,33,44,55,66,77,88,99]

    print(f"List1 = {list1}")
    print("-" * 80)

    # 11,22,33,44,55
    print("Values from 11 to 55")
    for i in range(0,5):
        print(f"{list1[i]}")

    print("-" * 80)
    print("Values from 66 to 99")
    for i in range(5,9):
        print(f"{list1[i]}")


# fun2()


#______________________________________________________
#slicing feature in python for list or tuple
#can be sliced easily without using loop
# syntax : collection[start:stop:step]
# internally it will call the range

def fun3():
    list1 = [11,22,33,44,55,66,77,88,99]

    print(f"List1 = {list1}")
    print("-" * 80)

    # 11 to 55
    sliced_list1 = list1[0:5:1]
    print(f"Sliced list1 : {sliced_list1}")
    sliced_list2 = list1[:5:1]
    print(f"Sliced list2 : {sliced_list2}")

    print("-" * 80)
    # 66 to 99
    sliced_list3 = list1[5:9:1]
    print(f"Sliced list3 : {sliced_list3}")
    sliced_list4 = list1[5::]
    print(f"Sliced list4 : {sliced_list4}")

# slicing on string
    print("-" * 80)

    str = "Sunbeam"

    sub_str = str[0:3]
    # sub_str = str[:3]
    print(f"substr = {sub_str}")

    sub_str = str[3:7]
    # sub_str = str[4:]
    print(f"substr = {sub_str}")



# fun3()

#___________________________________________________
# function to print the list in reverse order without using reverse function
def fun4():
    list1 = [11,22,33,44,55]
    print(f"list1 = {list1}")
    print("-" * 80)

    rev_list = list1[::-1]
    print(f"rev list = {rev_list}")


#palindrome 
    str = "Sunbeam"

    if str == str[::-1]:
        print("Its a palindrome")
    else:
        print("Its NOT a palindrome")


fun4()