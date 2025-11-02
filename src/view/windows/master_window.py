import customtkinter as CTk

from src.view.windows.authentication_interface.authentication_interface import AuthenticationInterface
from src.view.windows.register_interface.register_window import RegisterInterface

class MasterWindow(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, **kwargs):
        super().__init__(master, **kwargs)
        self.front_data = front_data
        self.current_frame = None
        self.show_login()

    def show_login(self):
        self._clear_interface()
        self.current_frame = AuthenticationInterface(self, self.front_data, switch_frame=self.show_register)
        self.current_frame.pack(expand=True, fill="both")

    def show_register(self):
        self._clear_interface()
        self.current_frame = RegisterInterface(self, self.front_data, switch_frame=self.show_login)
        self.current_frame.pack(expand=True, fill='both')

    def _clear_interface(self):
        if self.current_frame:
            self.current_frame.destroy()
