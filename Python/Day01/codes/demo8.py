#   initialization
#   while condition:
#       statement(s)
#       modification

#____________________________________________
# Print the table of any number
num = int(input("Enter the number :"))

i = 1

while i <= 10:
    print(f"{num} * {i} = {num * i}")
    i += 1   # or  i = i + 1(both are same)


#_________________________________
#factorial

n1 = int(input("Enter the number to print its factorial :"))

fact = 1
i = 1

while i <= n1:
    fact *= i   # fact = fact * i
    i += 1      # i = i + 1

print(f"{n1}!  =  {fact}")

