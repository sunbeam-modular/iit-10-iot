# block : 
# - group of statements 
# - must start with colon :
# - formed using indentation.

#   if condition:
#       statement(s)

#   if condition:
#       statement(s)
#   else:
#       statement(s)

#   if condition:
#       statement(s)
#   elif condition:
#       statement(s)
#   else:
#       statement(s)

#_______________________________________________________
# if - else block :
# check if the person is eligible for voting 

age = int(input("Enter your age :"))

if age <= 18:
    print("Cannot Vote.")
else:
    print("Eligible for voting.")


#________________________________________________________
# check if the number is even or odd.
num = int(input("Enter the number :"))

if num % 2 == 0:
    print(f"{num} is an even no.")
else:
    print(f"{num} is an odd no.")


#_______________________________________________
# Input the values for n1 and n2 from user. 
# Check if n1 and n2 are equal or greater or smaller.
n1 = int(input("Enter n1 :"))
n2 = int(input("Enter n2 :"))

if n1 == n2:
    print(f"{n1} and {n2} are Equal")
elif n1 > n2:
    print(f"{n1} is greater than {n2}")
else:
    print(f"{n1} is smaller than {n2}")

#________________________________________________
# Menu driven calculator using if-elif-else
num1 = int(input("Enter num1 :"))
num2 = int(input("Enter num2 :"))
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = int(input("Enter your choice :"))

if choice == 1:
    print(f"{num1} + {num2} = {num1 + num2}")
elif choice == 2:
    print(f"{num1} - {num2} = {num1 - num2}")
elif choice == 3:
    print(f"{num1} * {num2} = {num1 * num2}")
elif choice == 4:
    print(f"{num1} / {num2} = {num1 / num2}")
else:
    print("Invalid Choice.")

