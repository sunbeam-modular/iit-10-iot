# dictionary
# - collection of key-value pairs
# - the keys are always unique
# - keys should be of string type
#_____________________________________________________
# write a function to create a dictionary
def fun1():
    # empty dictionary using {}
    e1 = {}

    # empty dictionary using dict()
    e1 = dict()

    #Create a person dictionary with key-value pairs
    person = {
        "Name" : "Ram",
        "Age" : 30,
        "City" : "Pune",
        "Can_Vote" :True,
        "Hobbies" : ["trekking","Sleeping"]
    }
    print(f"Person : {person}")

    # get the list of keys
    print(f"keys : {person.keys()}")

    # get the list of values
    print(f"Values : {person.values()}")

# fun1()
#_____________________________________________
# function to read the values using keys
def fun2():
    # dictionary with key-value pairs
    person = {
        "Name" : "Ram",
        "Age" : 30,
        "City" : "Pune",
        "Can_Vote" :True,
        "Hobbies" : ["trekking","Sleeping"]
    }
     
    # read the values one by one separately using the keys

    print(f"Name : {person['Name']} ")
    print(f"Hobbies : {person['Hobbies']}")



    # read the values along with their keys dynamically using loop

    print("Person collection using a FOR loop :")
    for key in person:
        print(f"{key} : {person[key]}")

# fun2()

#______________________________________________________
# items() for the person dictionary :
# returns an object of dict_items (which is a list of tuples)
    # where every tuple is having two entries
    # 0: key, 1: value
        

def fun3():
    person = {
        "Name" : "Ram",
        "Age" : 30,
        "City" : "Pune",
        "Can_Vote" :True,
        "Hobbies" : ["trekking","Sleeping"]
    }

    print(f"Person items() : {person.items()}")    

    # iterate over the items collection 
    print("For loop over items():")
    for i in person.items():
        print(f"{i}")
        # NAme : Ram
        # Age : 30
        # City : Pune

    # iterate over the items collection by getting the 0 and 1st index of item
    print("For loop using tuple unpacking :")
    for key,value in person.items():
        print(f"key = {key}, value = {value}")

# fun3()
   
#_________________________________________________
#Function to add a key to the existing dictionary

def fun4():
    person = {
        "Name" : "Ram",
        "Age" : 30,
        "City" : "Pune",
        "Can_Vote" :True,
        "Hobbies" : ["trekking","Sleeping"]
    }

    # add a new key named 'qualification'
    # note: 
    # - if the key does not exist, it will be added as a new key-value pair
    # - if the key exists, then the value gets updated
    
    print(f"Person = {person}")

    person['qualification'] ="MCA"
    print(f"Person after adding qualification  = {person}")
 
    # update the age of the person
    person['Age'] = 35
    print(f"Person after updating age  = {person}")


    # if the key does not exists, we get an error. 
  #  print(f"Phone no : {person['Phone_no']}") # error

    # instead we can use a get() to get the key. if key not found, it returns None
    print(f"phone no : {person.get('Phone_no')}")
    
    # remove an existing key using del

    del person['qualification']

    print(f"Person after removing qualification : {person}")
fun4()