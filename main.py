import config as conf
from db_connector import db_connector 
from loader import JSONLoader
from exporter import JSONExporter

sql_create = "sql/create.sql"
sql_q1 = "sql/q1.sql"
sql_q2 = "sql/q2.sql"
sql_q3 = "sql/q3.sql"
sql_q4 = "sql/q4.sql"

def main():
    db_config = {
        "host": conf.host,
        "user": conf.user,
        "password": conf.password,
        "database": conf.dbname 
    }
    db = db_connector(db_config)

    ld = JSONLoader()

    db.execute_sql(sql_create)

    rooms_data, rooms_keys = ld.load_to_tuples("data/rooms.json")
    rooms_query = f"INSERT INTO rooms ({', '.join(rooms_keys)}) VALUES (%s, %s)"

    db.insert_many(rooms_query, rooms_data)

    students_data, students_keys = ld.load_to_tuples("data/students.json")
    sql_keys = [k if k != 'room' else 'room_id' for k in students_keys]
    placeholders = ", ".join(["%s"] * len(sql_keys))
    students_query = f"INSERT INTO students ({', '.join(sql_keys)}) VALUES ({placeholders})"

    db.insert_many(students_query, students_data)

    exp = JSONExporter("data_output")

    exp.export(db.select_to_dict(sql_q1), "q1.json")
    exp.export(db.select_to_dict(sql_q2), "q2.json")
    exp.export(db.select_to_dict(sql_q3), "q3.json")
    exp.export(db.select_to_dict(sql_q4), "q4.json")

if __name__ == "__main__":
    main()