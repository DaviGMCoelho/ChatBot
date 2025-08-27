import customtkinter as CTk

class FrameDataSignup(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, **kwargs):
        super().__init__(master, **kwargs)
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