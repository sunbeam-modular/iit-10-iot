#accessing values from list
# positive index and negative index

# list indexing
# - positive indexing
#   - the index starts from 0 and reches to len(list) - 1
# - negative indexing
#   - starts from -1 and reaches to -len(list)
#   - -1 always returns the last value of the collection
#   - -len(list) returns the first value of the collection

#__________________________________________________

def fun1():
    list1 = [11,22,33,44,55]

    # positive index : 0 to len-1 :
    print(f"List using positive index :")
    print(f"Value at index 0 :{list1[0]}") # 11
    print(f"Value at index 1 :{list1[1]}") # 22
    print(f"Value at index 2 :{list1[2]}") # 33
    print(f"Value at index 3 :{list1[3]}") # 44
    print(f"Value at index 4 :{list1[4]}") # 55


    print("-" * 80)
    # Negative index : -1 to -len
    print(f"List using negative index :")
    print(f"Value at index 4 = {list1[-1]}") # 55  list1[len-1]
    print(f"Value at index 3 = {list1[-2]}") # 44  list1[len-2]
    print(f"Value at index 2 = {list1[-3]}") # 33  list1[len-3]
    print(f"Value at index 1 = {list1[-4]}") # 22  list1[len-4]
    print(f"Value at index 0 = {list1[-5]}") # 11  list1[len-5]


fun1()

