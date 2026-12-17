# parameterized function definition:
def addition(p1,p2,p3):
    print(f"Addition = {p1+p2+p3}")


# addition(10,30,43)
# addition(12.3,45.3,16.56)


#_________________________________________________________
# function call with different types of parameters
def fun1(p1):
    print(f"Inside fun1 function.")
    print(f"p1 = {p1}, type = {type(p1)}")


# fun1(25)
# fun1(34.56)
# fun1("sunbeam")
# fun1(True)
# fun1(10 + 5j)

#_______________________________________
# parameterised function definition with type hinting
# write a function to check if the age is eligible for voting
# type hinting is just an information for the programmer about the type of parameter
# to be passed while the function the call.
# It does not raise any error if the same type pf parameter is not used while calling.

def vote_eligibility(age:int):
    if age >= 18:
        print(f"Eligible for voting.")
    else:
        print("NOT eligibile for voting.")


vote_eligibility(20)
vote_eligibility(15)
vote_eligibility(True)
# vote_eligibility("Sunbeam")


# Accept the age from the user and pass the age as parameter.

age = int(input("Enter the age :"))
vote_eligibility(age)

#_______________________________________________________






#_____________________________________________
