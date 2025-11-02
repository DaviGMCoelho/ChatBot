import customtkinter as CTk

from src.controller.user_controller import UserController
from src.view.popups.InformationMessage import InformationMessage

class FrameButtonAuth(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, switch, signin_frame, **kwargs):
        super().__init__(master, **kwargs)
        self.signin_frame = signin_frame
        self.switch = switch
        self.front_data = front_data

        self.btn_signin = CTk.CTkButton(self, text='Não tenho uma conta', command = lambda: self.switch("register"), text_color = self.front_data['text_color'], font=('Arial', 12, 'underline'), fg_color = 'White', width=self.front_data['width_button'])
        self.btn_signin.grid(row=0, column=0, padx=(0, 10))

        self.btn_signup = CTk.CTkButton(self, text='Entrar', command = self.signin_frame.button_signin, text_color = self.front_data['text_color'], fg_color = 'Light Gray', width=self.front_data['width_button'])
        self.btn_signup.grid(row=0, column=1, padx=(10, 0))


class FrameDataSignin(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, **kwargs):
        super().__init__(master, **kwargs)
        self.front_data = front_data

        self.lbl_cod_profile = CTk.CTkLabel(self, text = 'Identificador:', font=('Arial', 12, 'bold'), text_color = self.front_data['text_color'])
        self.lbl_cod_profile.grid(row=0, column=0, padx=5, pady=5)
        self.ent_cod_profile = CTk.CTkEntry(self, placeholder_text = 'Insira seu código de usuário', width = self.front_data['width_entry'], fg_color = self.front_data['fg_color'], placeholder_text_color = self.front_data['text_color'], text_color=self.front_data['text_color'])
        self.ent_cod_profile.grid(row=0, column=1, padx=10, pady=5)

        self.lbl_password = CTk.CTkLabel(self, text = 'Senha:', font=('Arial', 12, 'bold'), text_color = self.front_data['text_color'])
        self.lbl_password.grid(row=1, column=0, padx=5, pady=5)
        self.ent_password = CTk.CTkEntry(self, placeholder_text = 'Insira sua senha', width = self.front_data['width_entry'], show = '*', fg_color = self.front_data['fg_color'], placeholder_text_color = self.front_data['text_color'], text_color=self.front_data['text_color'])
        self.ent_password.grid(row=1, column=1, padx=10, pady=5)


class AuthenticationInterface(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, user_controller: UserController, switch_frame, **kwargs):
        super().__init__(master, **kwargs)
        self.front_data = front_data
        self.switch_frame = switch_frame
        self.user_controller = user_controller
        self.configure(fg_color='white')

        self.lbl_main_title = CTk.CTkLabel(self, text = 'Seja bem vindo!', text_color = self.front_data['text_color'], font=('Arial', 18, 'bold'))
        self.lbl_main_title.pack(padx=20, pady=(20, 0))
        self.lbl_desc = CTk.CTkLabel(self, text='Insira seus dados de acesso', text_color = self.front_data['text_color'], font=('Arial', 14))
        self.lbl_desc.pack(padx=5, pady=10)

        self.frm_signin = FrameDataSignin(self, self.front_data, fg_color=self.front_data['fg_color'], border_color=self.front_data['border_color'])
        self.frm_signin.pack(padx=5, pady=10)

        self.frm_button = FrameButtonAuth(self, self.front_data, self.switch_frame, signin_frame=self, fg_color=self.front_data['fg_color'], border_color=self.front_data['border_color'])
        self.frm_button.pack(padx=5, pady=10, side='bottom')


    def button_signin(self):
        cod_profile = self.frm_signin.ent_cod_profile.get()
        password = self.frm_signin.ent_password.get()
        message = self.user_controller.signin(cod_profile, password)
        if message['status']:
            InformationMessage(self, 'Sucesso', message['message'])
            self.switch_frame("chatbot")
        else:
            InformationMessage(self, 'Ocorreu um erro', message['message'])
