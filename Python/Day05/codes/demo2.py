# filter : Higher order built-in function
# used to select/filter certain values from the collection based on condition
# internally the filter iterates over the collections and call
# the condition function, if the condition function returns true, only
# then the original value gets added to the temporary collection
# USe filter only when you want to select from existing values
#_______________________________________________________
def fun1():
    #create a list having random numbers 
    list1 = [10,13,11,12,15,14,16,18,9,12,17,8,16]

# filter out the even numbers from the above list and store it in another list using loop
   

    even_list = []

    for n in list1:
        if n % 2 == 0:
            even_list.append(n)


# filter the even numbers without using the loop
# lambda function for even numbers 
            
    # filtering function
    even_no = lambda n : n % 2 == 0
    # filter
    even_no_list = list(filter(even_no,list1))
   
    print(f"list1 = {list1}")
    print(f"Even no. list = {even_no_list}")

# fun1()
#__________________________________________
#function to filter out students passed in the exam (marks 20 or above)
def fun2():
    list_of_marks = [15,25,20,19,22,17,30,35,39]


    # filteration function
    passed_marks = lambda n : n >= 20

    students_passed = list(filter(passed_marks,list_of_marks))

    print(f"list of marks = {list_of_marks}")
    print(f"Students passed = {students_passed}")

# fun2()

#_________________________________________________
# create the list of persons dictionaries(name,age,city,phone)
# find the persons eligible for voting
def fun3():
    people = [
        {"Name":"AAA","Age":30,"City" : "Pune","Phone":"1111111111"},
        {"Name":"BBB","Age":20,"City" : "Mumbai","Phone":"2222222222"},
        {"Name":"CCC","Age":15,"City" : "Pune","Phone":"3333333333"},
        {"Name":"DDD","Age":13,"City" : "Karad","Phone":"4444444444"},
        {"Name":"EEE","Age":35,"City" : "Pune","Phone":"5555555555"}
    ] 

    # filteration function
    eligible = lambda person : person['Age'] >= 18 

    #filter
    people_eligible_for_voting = list(filter(eligible,people))

    print(f"People : {people}")
    print(f"Eligible for voting : {people_eligible_for_voting}")

# fun3()

#_______________________________________________________
# persons from pune and eligible for voting
    
def fun4():
    people = [
        {"Name":"AAA","Age":30,"City" : "Pune","Phone":"1111111111"},
        {"Name":"BBB","Age":20,"City" : "Mumbai","Phone":"2222222222"},
        {"Name":"CCC","Age":15,"City" : "Pune","Phone":"3333333333"},
        {"Name":"DDD","Age":13,"City" : "Karad","Phone":"4444444444"},
        {"Name":"EEE","Age":35,"City" : "Pune","Phone":"5555555555"}
    ] 

    eligible_from_pune = lambda person : (person['Age'] >= 18) and (person['City'] == 'Pune')

    eligible_people_from_pune = list(filter(eligible_from_pune,people))

    print(f"people = {people}")
    print(f"eligible people from pune : {eligible_people_from_pune}")

fun4()