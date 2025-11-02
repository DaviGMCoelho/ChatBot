import customtkinter as CTk

from src.controller.chatbot_controller import ChatbotController
from src.controller.user_controller import UserController

from src.view.popups.ResponsiveDesign import ResponsiveDesign
from src.view.windows.authentication_interface import AuthenticationInterface
from src.view.windows.register_window import RegisterInterface
from src.view.windows.chatbot.chatbot_interface import ChatbotMainInterface

class MainWindow(CTk.CTk):
    def __init__(self, user_controller: UserController, chatbot_controller: ChatbotController):
        super().__init__()
        self.user_controller = user_controller
        self.chatbot_controller = chatbot_controller
        self.configure(fg_color='white')

        self.title('ChatBot')
        self.width = ResponsiveDesign.monitor_width(self)
        self.height = ResponsiveDesign.monitor_height(self)
        #self.geometry(f'{self.width}x{self.height}')
        self.front_data = {
            'width_entry': 190, 
            'width_button': 100, 
            'fg_color': 'White', 
            'border_color': 'White', 
            'text_color': 'Black', 
            'geometry': {'width': self.width, 'height': self.height}
            }
        self.frames = {
            "login": AuthenticationInterface(self, self.front_data, self.user_controller, self.show_frame),
            "register": RegisterInterface(self, self.front_data, self.user_controller, self.show_frame)
        }
        for frame in self.frames.values():
            frame.grid(row=0, column=0, sticky="nsew")
        self.show_frame("login")

    def show_frame(self, name):
        if name == "chatbot" and "chatbot" not in self.frames:
            self.frames["chatbot"] = ChatbotMainInterface(self, self.front_data, self.user_controller, self.chatbot_controller)
            self.frames['chatbot'].grid(row=0, column=0, sticky='nsew')
        frame = self.frames[name]
        frame.tkraise()
        if name == "chatbot":
            frame.chatbot_frame.frm_chat_messages.load_message_history()
