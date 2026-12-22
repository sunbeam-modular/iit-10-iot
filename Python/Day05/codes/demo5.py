# list comprehension as a replacement for filter
#__________________________________________________________
def fun1():
    list1 = [11,12,15,16,18,17,19,5,3,10]

# find even numbers from collection 
    # traditional for loop
    square_list = []

    for n in  list1:
        if n % 2 == 0:
            square_list.append(n)
    #________________________________
    # using filter :
    square = lambda n : n % 2 == 0
    square_list2 = list(filter(square,list1))

    #___________________________________
    # using list comprehension
    square_list3 = [n for n in list1 if n % 2 == 0]
    print(f"list1 = {list1}")
    print(f"square list : {square_list3}")

# fun1()
#___________________________________________
# students who passed in exam 
def fun2():
    marks = [15,30,32,20,19,25,22,27]

    passed_marks = [n for n in marks if n >= 20]

    print(f"marks = {marks}")
    print(f"passed marks = {passed_marks}")


fun2()




#_____________________________________________________