import sqlite3

class Database:
    DATABASE = r'data\database\chatbot.db'
    TABLES = r'data\database\db_setup\create_tables.sql'
    #INSERTS = r'database\db_setup\inserts.sql'

    
    @staticmethod
    def set_text_model(model, cod_profile):
        sql_query = Database._load_query(r'data\database\sql_queries\update\update_text_model.sql')
        data = (model, cod_profile)
        connection, cursor = Database._connect_database()
        
        with connection:
            cursor.execute(sql_query, data)



if __name__ == '__main__':
   print(Database.message_history("Dvia@334153"))
