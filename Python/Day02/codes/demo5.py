# optional parameters
# - the parameters which are defined with a default value
# - while calling the function, you may or may not pass the value to this parameter
#____________________________________________________________
# calculate simple interest using p,n,r as parameters


def simple_interest(p:int,n:int=3,r:int=10):
    si = p * n * r / 100
    print(f"Simple Interest = {si}")


simple_interest(20000,5,10)
simple_interest(30000,5,10)
simple_interest(50000,3,10)
simple_interest(40000,3)   # r = 10 will be taken as the default parameter
simple_interest(40000) # n = 3 and r= 10 will be taken as the default parameter

# provide 8 as the rate of interest

simple_interest(40000,r=8)
# p = 40000
# n = 3 (default)
# r = 8


# by default 8 value will be used for n, rather than for r
# here we can used the named arguments for function call

