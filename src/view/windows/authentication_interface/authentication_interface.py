import customtkinter as CTk

from src.controller.user_controller import UserController
from src.view.popups.InformationMessage import InformationMessage
from src.view.windows.chatbot.chatbot_interface import ChatbotMainInterface
from src.view.windows.authentication_interface.frames.frame_data_signin import FrameDataSignin
from src.view.windows.authentication_interface.frames.frame_auth_button import FrameButtonAuth


class AuthenticationInterface(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, switch_frame, **kwargs):
        super().__init__(master, **kwargs)
        self.front_data = front_data

        self.lbl_main_title = CTk.CTkLabel(self, text = 'Seja bem vindo!', text_color = self.front_data['text_color'], font=('Arial', 18, 'bold'))
        self.lbl_main_title.pack(padx=20, pady=(20, 0))
        self.lbl_desc = CTk.CTkLabel(self, text='Insira seus dados de acesso', text_color = self.front_data['text_color'], font=('Arial', 14))
        self.lbl_desc.pack(padx=5, pady=10)

        self.frm_signin = FrameDataSignin(self, self.front_data, fg_color=self.front_data['fg_color'], border_color=self.front_data['border_color'])
        self.frm_signin.pack(padx=5, pady=10)

        self.frm_button = FrameButtonAuth(self, self.front_data, switch=switch_frame, signin_frame=self, fg_color=self.front_data['fg_color'], border_color=self.front_data['border_color'])
        self.frm_button.pack(padx=5, pady=10, side='bottom')


    def button_signin(self):
        user = UserController()
        cod_profile = self.frm_signin.ent_cod_profile.get()
        password = self.frm_signin.ent_password.get()
        message = user.signin(cod_profile, password)
        InformationMessage(self, 'Sucesso', message['message'])
        
        main_interface = ChatbotMainInterface(self.front_data)
        main_interface.mainloop()
