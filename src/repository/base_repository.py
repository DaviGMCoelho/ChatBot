from data.database.relational.sqlite_database import Database

class BaseRepository:
    def __init__(self, database: Database):
        self.database = database

    def _connection(self):
        connection, cursor = self.database.connection()
        return connection, cursor

    def _load_query(self, query_path):
        query = self.database.load_query(query_path)
        return query
