# composition (composed-of)
# - tight coupling
# - strong relationship among the classes
# - different entities can NOT live separately
# - e.g. House is composed of rooms, 
#   - Car is composed-of an Engine, Human composed-of a heart

class Rooms:
    def __init__(self,name:str):
        self._name = name


    def print_room_details(self):
        print(f"Room Name :{self._name}")


class House:
    def __init__(self,owner:str,address:str):
        self._owner = owner
        self._address = address

        self._room = []

        r1 = Rooms("Living")
        self._room.append(r1)

        r2 = Rooms("Kitchen")
        self._room.append(r2)

        r3 = Rooms("Bedroom")
        self._room.append(r3)

    def print_house_details(self):
        print(f"Owner :{self._owner}")
        print(f"Address : {self._address}")

        print("Room details :")
        for r in self._room:
            r.print_room_details()



h1 = House("AAA","Hinjewadi Pune")
h1.print_house_details()