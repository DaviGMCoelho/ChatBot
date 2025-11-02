import customtkinter as CTk

from src.controller.user_controller import UserController
from src.view.popups.InformationMessage import InformationMessage

class FrameDataSignup(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, **kwargs):
        super().__init__(master, **kwargs)
        self.configure(fg_color='white')
        self.front_data = front_data


        self.lbl_username = CTk.CTkLabel(self, text = 'Apelido:', font=('Arial', 12, 'bold'), text_color = self.front_data['text_color'])
        self.lbl_username.grid(row=0, column=0, padx=5)
        self.ent_username = CTk.CTkEntry(self, placeholder_text = 'Insira seu nome de usuário', width = self.front_data['width_entry'], fg_color = self.front_data['fg_color'], placeholder_text_color = self.front_data['text_color'], text_color=self.front_data['text_color'])
        self.ent_username.grid(row=0, column=1, padx=10)

        self.lbl_password = CTk.CTkLabel(self, text = 'Senha', font=('Arial', 12, 'bold'), text_color = self.front_data['text_color'])
        self.lbl_password.grid(row=1, column=0, padx=5)
        self.ent_password = CTk.CTkEntry(self, placeholder_text = 'Insira sua senha', width = self.front_data['width_entry'], show = '*', fg_color = self.front_data['fg_color'], placeholder_text_color = self.front_data['text_color'], text_color=self.front_data['text_color'])
        self.ent_password.grid(row=1, column=1, padx=10)

        self.lbl_conf_password = CTk.CTkLabel(self, text = 'Confirmação de Senha', font=('Arial', 12, 'bold'), text_color = self.front_data['text_color'])
        self.lbl_conf_password.grid(row=2, column=0, padx=5)
        self.ent_conf_password = CTk.CTkEntry(self, placeholder_text = 'Insira sua senha novamente', width = self.front_data['width_entry'], show = '*', fg_color = self.front_data['fg_color'], placeholder_text_color = self.front_data['text_color'], text_color=self.front_data['text_color'])
        self.ent_conf_password.grid(row=2, column=1, padx=10)


class FrameButtonRegister(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, switch, signup_frame, **kwargs):
        super().__init__(master, **kwargs)
        self.front_data = front_data
        self.switch = switch
        self.signup_frame = signup_frame
        
        self.btn_signin = CTk.CTkButton(self, text='Já tenho uma conta', command = lambda: self.switch("login"),
                                        text_color = self.front_data['text_color'], font=('Arial', 12, 'underline'), fg_color = 'White', width=self.front_data['width_button'])
        self.btn_signin.grid(row=0, column=0, padx=(0, 10))

        self.btn_signup = CTk.CTkButton(self, text='Cadastrar', command = self.signup_frame.button_signup, text_color = self.front_data['text_color'], fg_color = 'Light Gray', width=self.front_data['width_button'])
        self.btn_signup.grid(row=0, column=1, padx=(10, 0))


class RegisterInterface(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, user_controller: UserController, switch_frame, **kwargs):
        super().__init__(master, **kwargs)
        self.front_data = front_data
        self.user_controller = user_controller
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
        username = self.frm_signup.ent_username.get()
        password = self.frm_signup.ent_password.get()
        conf_password = self.frm_signup.ent_conf_password.get()
        message, cod_profile = self.user_controller.signup(username, password, conf_password)
        if message['status']:
            title = 'Cadastro realizado com sucesso!'
            warning = f'Seu código de identificação: {cod_profile}, anote!'
            InformationMessage(self, title, warning)
            self.switch("chatbot")
            
        else:
            title = 'Ocorreu um erro!'
            warning = f'Erro: {message['message']}'
            InformationMessage(self, title, warning)