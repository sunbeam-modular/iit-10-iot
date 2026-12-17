
# lambda function
# - anonymous function or unnamed function
# - It can contain only expressions, and can't include statements in the body.
# - It is written as a single line of execution
# - syntax:
#   <var name> = lambda <parameters>: <expression>

# square function

def square(num):
    return num ** 2

res = square(25)
print(f"res of sqaure fun = {res}")

#________________________________________
#lambda for the above sqaure fun

res = lambda num : num ** 2
print(f"res of lambda fun = {res(25)}")

#_______________________________________________
# addition function :
def addition(n1,n2,n3):
    return n1 + n2 + n3

res = addition(10,20,30)
print(f"Result of addition fun = {res}")

#_________________________________________
# lambda for the above addition function

res = lambda n1,n2,n3 : n1+n2+n3

print(f"Result of lambda fun = {res(10,20,30)}")

#_______________________________________________
