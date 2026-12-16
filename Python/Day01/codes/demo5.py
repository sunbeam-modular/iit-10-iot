# operators  : 
# arithmetic : + - * / % //(floor division(int)), ** (powerof)
# logical : and or not
# Bitwise : & | ~ ^  <<  >> 
# relational  : < <= > >= != ==

num1 = int(input("Enter num1 :")) # 9
num2 = int(input("Enter num2 :")) # 5

print(f"{num1} + {num2} = {num1 + num2}")
#         9    +   5    =   14
print(f"{num1} - {num2} = {num1 - num2}")

print(f"{num1} * {num2} = {num1 * num2}")

print(f"{num1} / {num2} = {num1 / num2}")

print(f"{num1} // {num2} = {num1 // num2}")

print(f"{num1} % {num2} = {num1 % num2}")

print(f"{num1} ** {num2} = {num1 ** num2}")


#________________________________________________________
# Operators with special meaning : + , * 
# Concatenation op : +
str1 = "Sunbeam"
str2 = "Info"

print(f"{str1 + ' ' + str2}")


# repeatition op : *
print("+" * 100)
print("-" * 100)
print("-*-" * 50)