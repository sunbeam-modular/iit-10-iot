# using filter and map together
# Always first use the filter to filter out the values from the collection
# Then apply map to transform the filtered values

#___________________________________________________
# square of every even number from collection
def fun1():
    list1 = [11,13,9,10,14,8,15,7,12,5,19,16]

    # filter out the even nos.
    even_nos = lambda n : n % 2 == 0
    list_of_even_nos = list(filter(even_nos,list1))

    print(f"list1 = {list1}")
    print(f"List of even nos = {list_of_even_nos}")


    # transform the even nos.
    square = lambda n : n ** 2

    square_of_even_nos = list(map(square,list_of_even_nos))
    print(f"Square of even nos. = {square_of_even_nos}")



# fun1()

#_______________________________________________
# phone numbers of people eligible for voting
def fun2():
    people = [
        {"Name":"AAA","Age":30,"City" : "Pune","Phone":"1111111111"},
        {"Name":"BBB","Age":20,"City" : "Mumbai","Phone":"2222222222"},
        {"Name":"CCC","Age":15,"City" : "Pune","Phone":"3333333333"},
        {"Name":"DDD","Age":13,"City" : "Karad","Phone":"4444444444"},
        {"Name":"EEE","Age":35,"City" : "Pune","Phone":"5555555555"}
    ] 

    # filter out the people eligible for voting
    eligible_people = lambda person : person['Age'] >= 18

    eligible_people_list = list(filter(eligible_people,people))

    print(f"People = {people}")
    print(f"eligible people = {eligible_people_list}")




    # transform the above list for only the phone numbers of eligible people

    #tranformation function
    phone_no = lambda person : person['Phone']
    
    phone_of_eligible_people= list(map(phone_no,eligible_people_list))
    print(f"phone no = {phone_of_eligible_people}")


fun2()