# map
# - higher order built-in function
#   - function which accepts another function as an argument
# - used for transforming all the values from a collection
# - internally map() iterates over the collection (2nd parameter)
#   and calls the transformation function (1st parameter) for every
#   single iteration
# - the returned value of the transformation function will be 
#   collected in a collection and the result collection will be returned 
# - use map() to transform every value in the collection to another value 
#   based on a transformation logic 
#___________________________________________________
# function to create a list containing square of every number from given list : using loop

def fun1():
    list1 = [11,22,33,44,55]

    list2 = []

    for n in list1:
        list2.append(n ** 2)

    print(f"list1 : {list1}")
    print(f"list2 : {list2}")

# fun1()


#___________________________________________________
# squares of numbers using map :
# instead of using the loop we can automate the above code using map

def fun2():
    list1 = [11,22,33,44,55]

    # function for square of a number
    
    # def square(n):
     #   return n ** 2    

    # transformation function :
    sqr = lambda n : n ** 2

    sqr_list = list(map(sqr,list1))
    
    print(f"list1 = {list1}")
    print(f"sqr_list = {sqr_list}")


# fun2()
#internally map function iterates over the list collection
# and call the transformation function for every iteration
# the returned value is collected in the collection.
# it returns the map object, we can convert it into the list or tuple

#___________________________________________
#function to  convert the list of strings to upper case using map
def fun3():
    list_of_cities = ['pune','mumbai','delhi','karad','satara']

    # using for loop :

    upper_case_cities = []

    for city in list_of_cities:
        upper_case_cities.append(city.upper())

    print(f"Cities in lower case : {list_of_cities}")
    print(f"Cities in upper case using for loop : {upper_case_cities}")

    # using map 
    print("Output using map :")

    # transformation function
    upper_str = lambda str : str.upper()

    upper_cities = list(map(upper_str,list_of_cities))
    print(f"upper case cities using map : {upper_cities}")



# fun3()
#______________________________________________
# convert every sal to new sal with 10% bonus
def fun4():
    salaries = [10.2,13.5,9.8,11.3,15.4]

    # transformation function
    new_salary = lambda salary : salary + (salary * 0.10)

    bonus = list(map(new_salary,salaries))

    print(f"salaries = {salaries}")
    print(f"New salaries = {bonus}")

fun4()

#_______________________________________

