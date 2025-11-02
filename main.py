'''
Initializes the program by creating the local database and open the authentication interface.

Classes:
    Main

Methods:
    start_program: Verifies if a database file exists and opens the authentication window.
'''

import os

from data.database.relational.sqlite_database import Database
from src.repository.chat_repository import ChatRepository
from src.repository.user_repository import UserRepository
from src.utils.utilities import Utilities
from src.validation.message_validation import MessageValidation
from src.validation.user_validation import UserValidation
from src.Manager.model_manager import ModelManager
from src.service.chatbot_service import ChatbotService
from src.service.user_service import UserService
from src.controller.chatbot_controller import ChatbotController
from src.controller.user_controller import UserController
from src.Model.Entities.CurrentUser import CurrentUser
from src.view.main_window import MainWindow

class Main():
    '''
    Manages all initialization-related methods for starting the program.

    Methods:
        start_program(): 
            Creates the database file if it does not exist and opens the authentication window. 
    '''
    def __init__(self):
        self.current_user = CurrentUser()
        self.database = Database()
        self.chat_repository = ChatRepository(self.database)
        self.user_repository = UserRepository(self.database)
        self.utilities = Utilities()
        self.message_validation = MessageValidation(self.utilities)
        self.user_validation = UserValidation(self.user_repository, self.utilities)
        self.model_manager = ModelManager(self.utilities)
        self.chatbot_service = ChatbotService(self.chat_repository, self.current_user, self.model_manager)
        self.user_service = UserService(self.user_validation, self.user_repository, self.utilities, self.current_user)
        self.user_controller = UserController(self.user_service)
        self.chatbot_controller = ChatbotController(self.chatbot_service)

    def start_program(self):
        '''
        Create the database file and opens the authentication window.
        '''
        if not os.path.exists(r'data\database\relational\chatbot.db'):
            database = Database()
            database.init_database()
        window = MainWindow(self.user_controller, self.chatbot_controller)
        window.mainloop()

main = Main()
main.start_program()
