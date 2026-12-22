#list comprehension :
# list comprehension as a replacement for map

#______________________________________
def fun1():
    list1 = [11,22,33,44,55]
# get the square of each number and store in new collection : 

# use map
    square = lambda n : n ** 2
    square_list = list(map(square,list1))

# using traditional for loop append the sqaures of numbers in the new list

    list2 = []
    for n in list1:
        list2.append(n ** 2)


#using list comprehension :
    square2 = [n ** 2 for n in list1]

        #[return_value  for_loop   filter]
    print(f"list1 = {list1}")
    print(f"sqaure of list using comprehension = {square2}")

# fun1()

#___________________________________________________
# comprehension uses syntax of traditional for loop
# divided into 3 parts :
#   return value
#   for loop (iteration)
#   filter condition
# [return_value FOR loop iteration [filter condition]]
# No change in performance : just ease of syntax

#list comprehension for squares of numbers
# number will bring each value from the list collection,
# number ** 2 will make the square of it and 
# return it into the sqaures collection one by one
# filter condition is used for filter

#_____________________________________________
# convert strings in upper case using list comprehension
def fun2():
    courses = ["dac","dmc","dbda","ditiss","desd"]
    #using map :

    upper_str = lambda str : str.upper()
    upper_case_courses1 = list(map(upper_str,courses))

    # using list comprehension
    upper_case_courses2= [str.upper() for str in courses]
    print(f"courses = {courses}")
    print(f"upper case courses : {upper_case_courses2}")


# fun2()

#__________________________________________________
# salaries with 10% hike

def fun3():
    salaries = [10,14,9,16,15]

    new_salary = [salary+(salary*0.10) for salary in salaries]

    print(f"salaries = {salaries}")
    print(f"new salaries = {new_salary}")


fun3()
#_______________________________________________

#List comprehension :

# var = [transformation_logic_return for loop filteration]

# for map :
# var = [transformation_logic_to_return for loop]

# for filter :
# var = [return for loop filter]
