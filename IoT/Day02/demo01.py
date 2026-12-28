
def add_moisture_level():
    # Take input(id, level) from user
    id = int(input("Enter id : "))
    level = int(input("Enter level : "))

    query = f"insert into moisture(id, level) values({id}, {level});"

    from database import execute_query
    execute_query(query)


def get_moisture_levels():
    query = "select * from moisture;"

    from database import execute_select_query
    data = execute_select_query(query)
    print("Moisture levels :")
    print(data)

add_moisture_level()
get_moisture_levels()