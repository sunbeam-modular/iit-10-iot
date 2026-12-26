
# create database -- myIoTApp
# create Table -- sensorsLog
#       sensorId
#       type
#       value
#       location
#       time


from sensorsLog import sensorLog
from database import execute_select_query

# v1 = sensorLog()
# v1.accept_sensorLog()
# v1.display_sensorLog()

v2 = sensorLog()
v2.add_sensorLog()
# fetch all record from table and display
query = "select * from sensorslog;"
logs = execute_select_query(query)
print("Sensor's Log = ", logs)