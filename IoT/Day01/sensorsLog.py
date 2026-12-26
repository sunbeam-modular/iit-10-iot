from database import execute_query


class sensorLog:
    def __init__(self, id = 0, type = "", value = 0.0, location = ""):
        self.__id = id
        self.__type = type
        self.__value = value
        self.__location = location

    def accept_sensorLog(self):
        self.__id = int(input("Enter sensor id : "))
        self.__type = input("Enter sensor type : ")
        self.__value = float(input("Enter sensor value : "))
        self.__location = input("Enter sensor location : ")

    def display_sensorLog(self):
        print(self.__id, self.__type, self.__value, self.__location)

    def add_sensorLog(self):
        self.accept_sensorLog()
        query = f"                          \
            insert into sensorslog(id, type, value, location) values(  \
            {self.__id},                     \
            '{self.__type}',               \
            {self.__value},                 \
            '{self.__location}'             \
        );"
        execute_query(query)
