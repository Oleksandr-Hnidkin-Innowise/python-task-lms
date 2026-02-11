import psycopg2
from psycopg2.extras import RealDictCursor

class db_connector:
    def __init__(self, config_dict):
        self.params = config_dict
    
    def execute_sql(self, script_path):
        with open(script_path, 'r') as f:
            sql = f.read()

        with psycopg2.connect(**self.params) as conn:
            with conn.cursor() as cursor:
                cursor.execute(sql)

                if cursor.description: 
                    print(f"Result: {cursor.fetchall()}")
                else:
                    print("Query executed successfully!")

    def insert_many(self, query, data):
        with psycopg2.connect(**self.params) as conn:
            with conn.cursor() as cursor:
                cursor.executemany(query, data)
                
    def select_to_dict(self, script_path):
        with open(script_path, 'r') as f:
            sql = f.read()

        with psycopg2.connect(**self.params) as conn:
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute(sql)
                return cursor.fetchall()