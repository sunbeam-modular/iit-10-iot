# comprehension, replacement for map and filter :

# comprehension
# - the sequence of execution
#   - for loop (iteration): for number in numbers
#   - if present, the filter condition: if number % 2 == 0 
#   - return value (transformation): number ** 2

#_____________________________________________________
# squares of even number from list of numbers using comprehension

def fun1():
    list1 = [10,13,15,14,12,17,11,16,19,18,20]

    square_of_even_nos = [n ** 2 for n in list1 if n % 2 == 0]

    print(f"list1 = {list1}")
    print(f"square of even nos :{square_of_even_nos}")

# fun1()

#_____________________________________________

# phone numbers of persons eligible for voting

def fun2():
    people = [
        {"Name":"AAA","Age":30,"City" : "Pune","Phone":"1111111111"},
        {"Name":"BBB","Age":20,"City" : "Mumbai","Phone":"2222222222"},
        {"Name":"CCC","Age":15,"City" : "Pune","Phone":"3333333333"},
        {"Name":"DDD","Age":13,"City" : "Karad","Phone":"4444444444"},
        {"Name":"EEE","Age":35,"City" : "Pune","Phone":"5555555555"}
    ] 

    phone_of_eligible_people =  [person['Phone'] for person in people if person['Age'] >= 18]

    print(f"people = {people}")
    print(f"phone : {phone_of_eligible_people}")

fun2()


