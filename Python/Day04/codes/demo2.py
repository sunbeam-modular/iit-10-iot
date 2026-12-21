#set
# - unordered collection of unique values
# - is specified using {}
# - cannot get the values using index
# - set can be mutable and immutable(frozen set)

#_________________________________________________
#function to create a set :
def fun1():
    s1 = {11,22,33,44,55}
    print(f"s1 = {s1}, type = {type(s1)}")



# create a set with duplicate values
    s2 = {11,44,33,11,22,33,44,22,11,44,55}
    print(f"s2 = {s2}, type = {type(s2)}")




# create an empty set
    empty_list = []
    empty_tuple = ()
    empty_Set = {} # empty dictionary
    empty_set = set()

    print(f"empty_list = {empty_list}, type = {type(empty_list)}")
    print(f"empty_tuple = {empty_tuple}, type = {type(empty_tuple)}")
    print(f"empty_Set = {empty_Set}, type = {type(empty_Set)}") # dictionary
    print(f"empty_set = {empty_set}, type = {type(empty_set)}") # set


# fun1()

#___________________________________________________
# function to add values in the set using add()
def fun2():
    s1 = {11,22,33,44,55}

    print(f"s1 = {s1}")
    
    s1.add(100)
    print("After adding 100")
    print(f"s1 = {s1}")

    s1.add(25)
    print("After adding 25")
    print(f"s1 = {s1}")


# fun2()


#__________________________________________________
# remove values from the set using remove()
def fun3():
    s1 = {11,22,33,44,55,66}
    print(f"s1 = {s1}")

    s1.remove(22)

    print(f"s1 after remove = {s1}")

    s1.remove(55)
    print(f"s1 after remove = {s1}")

# fun3()

#_____________________________________________
# function to create 2 sets for intersection, union,minus(difference)
    
def fun4():
    s1 = {11,22,33,44,55,66}
    s2 = {55,66,77,88,99}

    print(f"s1 ={s1}")
    print(f"s2 ={s2}")

    print(f"s1 Intersection s2 = {s1.intersection(s2)}") # 55, 66
    print(f"s2 Intersection s1 = {s2.intersection(s1)}") # 55, 66

    print(f"s1 union s2 = {s1.union(s2)}") # 11,22,33,44,55,66,77,88,99
    print(f"s2 union s1 = {s2.union(s1)}") # 11,22,33,44,55,66,77,88,99

    print(f"s1 difference s2 = {s1.difference(s2)}") # 11,22,33,44
    print(f"s2 difference s1 = {s2.difference(s1)}") # 77,88,99


# fun4()




#___________________________________________
# use of set : Can be used to get unique values from the collection
# write a function to get unique cities from a list of cities :

def fun5():
    cities = ["Pune","Mumbai","Satara","Pune","Satara","Pune","Mumbai","Karad"]

    print(F"Cities = {cities}")

    unique_cities = set(cities)
    print(f"Unique cities = {unique_cities}")

    unique_cities_list = list(unique_cities)


# fun5()


#______________________________________
# print the set : 
    # read all the values using loop
def fun6():
    s1 = {11,22,33,44,55,66,77,88,99}

    for num in s1:
        print(f"num = {num}")


# fun6()
#______________________________________________
# immutable set of unique values : frozenset
    # note
    # - since the frozenset is immutable, add/remove are not supported


def fun7():
    s1 = frozenset([11,22,33,44,55])

    print(f"s1 = {s1}, type = {type(s1)}")

fun7()      

#_____________________________________________________________
