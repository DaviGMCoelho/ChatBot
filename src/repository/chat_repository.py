from src.repository.base_repository import BaseRepository
class ChatRepository (BaseRepository):
    def insert_message(self, message, cod_profile):
        sql_message = self._load_query(r'data\database\relational\queries\chatbot\insert\insert_message.sql')
        sql_profile = self._load_query(r'data\database\relational\queries\user\select\select_profile_id.sql')

        connection, cursor = self._connection()
        with connection:
            cursor.execute(sql_profile, (cod_profile,))
            profile_id = cursor.fetchone()[0]

            data = (message.origin, message.content, profile_id)
            cursor.execute(sql_message, data)


    def message_history(self, cod_profile: str):
        sql_messages = self._load_query(r'data\database\relational\queries\chatbot\select\select_messages.sql')
        sql_profile_id = self._load_query(r'data\database\relational\queries\user\select\select_profile_id.sql')
        connection, cursor = self._connection()
        with connection:
            cursor.execute(sql_profile_id, (cod_profile,))
            profile_id = cursor.fetchone()
            cursor.execute(sql_messages, profile_id)
        messages = cursor.fetchall()
        new_messages = [{'role': role, 'content': content} for role, content in messages]
        return new_messages
