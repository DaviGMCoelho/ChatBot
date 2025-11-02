import customtkinter as CTk

from src.controller.chatbot_controller import ChatbotController
from src.controller.user_controller import UserController

class ProfileConfigInterface(CTk.CTkToplevel):
    def __init__(self, front_data: dict, user_controller: UserController, chatbot_controller: ChatbotController, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.front_data = front_data
        self.user_controller = user_controller
        self.chatbot_controller = chatbot_controller
        self.ia_models = self.chatbot_controller.get_ia_models()
        self.configure(fg_color='white')
        self.geometry("400x300")

        self.user_data = self.user_controller.get_profile_data()
        self.lbl_cod_profile = CTk.CTkLabel(self, text='Identificador:', font=('Arial', 12, 'bold'), text_color = self.front_data['text_color'])
        self.lbl_cod_profile.grid(row=1, column=0, padx=5, pady=5)
        self.lbl_text_cod_profile = CTk.CTkLabel(self, text= self.user_data['cod_profile'], font=('Arial', 12, 'bold'), text_color = self.front_data['text_color'])
        self.lbl_text_cod_profile = CTk.CTkLabel(self, text= self.user_data['cod_profile'], font=('Arial', 12, 'bold'), text_color = self.front_data['text_color'])
        self.lbl_text_cod_profile.grid(row=1, column=1, padx=5, pady=5)

        self.lbl_dropdown = CTk.CTkLabel(self, text = 'Modelo de texto:', font=('Arial', 12, 'bold'), text_color = self.front_data['text_color'])
        self.lbl_dropdown.grid(row=3, column=0, padx=5, pady=5)
        self.model_name = CTk.StringVar(value=self.user_data['text_model'])
        self.opt_models_ia = CTk.CTkOptionMenu(self, values= self.ia_models['message'], width = self.front_data['width_entry'], variable = self.model_name, font=('Arial', 12, 'bold'), text_color = self.front_data['text_color'], dropdown_text_color = self.front_data['text_color'], \
                                              button_color = 'light gray', button_hover_color='light gray', dropdown_fg_color='white', dropdown_hover_color='light gray', fg_color='white', command=self.get_model)
        self.opt_models_ia.grid(row=3, column=1, padx=5, pady=5)
        self.opt_models_ia.grid(row=3, column=1, padx=5, pady=5)

        self.btn_confirm = CTk.CTkButton(self, text='Confirm', command=self.confirm_alterations)
        self.btn_confirm.grid(row=4, column=0, padx=5, pady=5)


    def get_model(self, choice):
        self.model_name = CTk.StringVar(value=choice)

    def get_main_text_model(self):
        text_model = self.chatbot_controller.get_main_models()
        if text_model['text_model']:
            return text_model['text_model']
        return 'Sem modelo definido'

    def confirm_alterations(self):
        model = self.model_name.get()
        self.user_controller.edit_model(model)
