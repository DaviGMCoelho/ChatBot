import customtkinter as CTk

from src.controller.user_controller import UserController
from src.view.popups.InformationMessage import InformationMessage
from src.view.windows.chatbot.chatbot_interface import ChatbotMainInterface
from src.view.windows.register_interface.frames.frame_data_signup import FrameDataSignup
from src.view.windows.register_interface.frames.frame_register_button import FrameButtonRegister

class RegisterInterface(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, switch_frame, **kwargs):
        super().__init__(master, **kwargs)
        self.front_data = front_data
        self.switch = switch_frame

        self.lbl_main_title = CTk.CTkLabel(self, text = 'Seja bem vindo!', text_color = self.front_data['text_color'], font=('Arial', 18, 'bold'))
        self.lbl_main_title.pack(padx=20, pady=(20, 0))
        self.lbl_desc = CTk.CTkLabel(self, text='Insira seus dados para se cadastrar!', text_color = self.front_data['text_color'], font=('Arial', 14))
        self.lbl_desc.pack(padx=5, pady=10)

        self.frm_signup = FrameDataSignup(self, self.front_data, fg_color=self.front_data['fg_color'], border_color=self.front_data['border_color'])
        self.frm_signup.pack(padx=5, pady=10)

        self.frm_button = FrameButtonRegister(self, self.front_data, self.switch, signup_frame=self, fg_color=self.front_data['fg_color'], border_color=self.front_data['border_color'])
        self.frm_button.pack(padx=5, pady=10, side='bottom')


    def button_signup(self):
        user = UserController()
        username = self.frm_signup.ent_username.get()
        password = self.frm_signup.ent_password.get()
        conf_password = self.frm_signup.ent_conf_password.get()
        message, cod_profile = user.signup(username, password, conf_password)
        if message['status']:
            title = 'Cadastro realizado com sucesso!'
            warning = f'Seu código de identificação: {cod_profile}, anote!'
            InformationMessage(self, title, warning)

            main_interface = ChatbotMainInterface(self.front_data)
            main_interface.mainloop()
        else:
            title = 'Ocorreu um erro!'
            warning = f'Erro: {message['message']}'
            InformationMessage(self, title, warning)