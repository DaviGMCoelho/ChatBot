import customtkinter as CTk

from src.controller.user_controller import UserController
from src.controller.chatbot_controller import ChatbotController

from view.windows.profile_config_interface import ProfileConfigInterface
class FrameOptionChats(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, user_controller: UserController, chatbot_controller: ChatbotController, **kwargs):
        super().__init__(master, **kwargs)
        self.front_data = front_data
        self.user_controller = user_controller
        self.chatbot_controller = chatbot_controller

        self.width = (self.front_data['geometry']['width'] / 3) + 12
        self.height = (self.front_data['geometry']['height'] / 1.141)

        btn_profiledata = CTk.CTkButton(self, text='Perfil', command=self.open_ProfileConfigInterface)
        btn_profiledata.grid(row=0, column=0)

        self.config_interface = None

    def open_ProfileConfigInterface(self):
        if self.config_interface is None or not self.config_interface.winfo_exists():
            self.config_interface = ProfileConfigInterface(master=self, user_controller=self.user_controller, chatbot_controller=self.chatbot_controller, front_data=self.front_data)
            self.config_interface.grab_set()
            self.config_interface.focus()
            self.config_interface.wait_window()
        else:
            self.config_interface.focus()
