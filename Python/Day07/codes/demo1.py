# file handling
# - operations
#   - write to a file
#   - read the contents from a file
#   - append new content to the existing file
# - modes to open a file
#   - w: 
#     - used to open a file for writing
#     - if a file does not exist, it gets created automatically
#     - the old contents will be removed and new contents will be overwitten
#   - a:
#     - used to append contents to the file at the end of the file
#     - existing contents will NOT be removed
#   - r:
#     - used to read the contents of a file
#     - if file does NOT exists, the open() raises an error
# - performing operations using with block
#   - with block auto closes the file (no need to call file.close())
# - tell()
#   - returns the file pointers position 
#   - when a file is opened, the file pointer start pointing to 0th position
# - seek()
#   - used to set the file pointers location in the file
#__________________________________________________________
def fun1():
    # open a file named myfile.txt in w mode to write 
    f1 = open("myfile.txt","w")

    # write to a file 
    f1.write("Data :\n")
    
    # get the input from user
    name = input("Enter your name :")
    city = input("Enter your city :")
    age = int(input("Enter your age :"))
    
    # write the information to the file
    f1.write(f"Name = {name}\n")
    f1.write(f"City = {city}\n")
    f1.write(f"Age = {age}\n")
    f1.write("-" * 50)
    f1.write("\n")

    # close the file
    print("Contents written into the file.")
    f1.close()


# fun1()

#_________________________________________________________
def fun2():

    # open a file named myfile.txt in append mode
    f1 = open("myfile.txt","a")

    # get the input from user
    name = input("Enter the name :")
    city = input("Enter the city :")
  
    # write the information to the file
    f1.write(f"Name = {name}\n")
    f1.write(f"City = {city}\n")
    f1.write("-" * 80)
    f1.write("\n")

    # close the file
    print("Contents written in the file : ")
    f1.close()

# fun2()
#____________________________________________________________
def fun3():
    # open the file to read the contents
    f1 = open("myfile.txt","r")

    # read the entire contents of file
    contents = f1.read()
    print(f"Contents from the file : {contents}")

    # close the file
    f1.close()

# fun3()
#________________________________________________________
def fun4():

    # open the file to read the contents
    f1 = open("myfile.txt","r")

    # read the first 100 characters from the file
    contents = f1.read(100)

    print(f"First 100 chars : {contents}")

    # read the next 100 characters from the file
    contents = f1.read(100)
    print(f"First 100 chars : {contents}")


    # close the file
    f1.close()

#fun4()

#____________________________________________________
def fun5():

    # open the file to read the contents
    f1 = open("myfile.txt","r")

    # get the file pointer position using tell()
    print(f"file pointer position = {f1.tell()}")   # 0
  
    # read the first 100 characters from the file
    contents = f1.read(100)

    # get the file pointer position using tell()
    print(f"file pointer position after reading 100 chars = {f1.tell()}")   # 101



    # skip 50 and point to the 150th character using seek(150)
    f1.seek(150)
    
    # get the file pointer position
    print(f"file pointer position after reading 100 chars = {f1.tell()}")   # 0

    
    
    # read the next 50 characters from the file
    contents = f1.read(100)
    
    
    # close the file

    f1.close()

fun5()

#__________________________________________________________
def fun6():
    # open the file  using "with" block

    # f1 = open("myfile.txt","r")
    
    with open("myfile","r") as f1:
 
        # perform the file operations
        contents = f1.read()
    
        # no need to close the file
        # as the with block auto closes the file