# Create a Car class with the below methods :
# - __init__
# - print_info
# - affordable
#_________________________________________________________

class Car:
    def __init__(self,Model:str,Company:str,Price:int):
        self.model = Model
        self.company = Company
        self.price = Price


    def print_car_details(self):
        print(f"Car Name :{self.model}")
        print(f"Car Company : {self.company}")
        print(f"Car Price :{self.price}")

    def can_afford(self):
        if self.price >= 15:
            print("Cannot Afford.")
        else:
            print("Can Afford")
        
        
C1 = Car("Nexon","Tata",12)
C2 = Car("Fortuner","Toyota",50)

C1.print_car_details()
C2.print_car_details()

C1.can_afford()
C2.can_afford()

