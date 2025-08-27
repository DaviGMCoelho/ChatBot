import customtkinter as CTk


class FrameButtonAuth(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, switch, signin_frame, **kwargs):
        super().__init__(master, **kwargs)
        self.signin_frame = signin_frame
        self.switch = switch
        self.front_data = front_data

        self.btn_signin = CTk.CTkButton(self, text='Não tenho uma conta', command = lambda: self.switch(), text_color = self.front_data['text_color'], font=('Arial', 12, 'underline'), fg_color = 'White', width=self.front_data['width_button'])
        self.btn_signin.grid(row=0, column=0, padx=(0, 10))

        self.btn_signup = CTk.CTkButton(self, text='Entrar', command = lambda: self.signin_frame.button_signin(), text_color = self.front_data['text_color'], fg_color = 'Light Gray', width=self.front_data['width_button'])
        self.btn_signup.grid(row=0, column=1, padx=(10, 0))
        