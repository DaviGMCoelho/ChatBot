import customtkinter as CTk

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
