# Returning values from the function :
# - By default the function returns None.



def fact(num:int):
    fact = 1
    i = 1
    while i <= num:
        fact = fact * i
        i = i + 1

    return fact

num = int(input("Enter the number to find its factorial :"))

res = fact(num)
print(f"Result of {num}! = {res}")

