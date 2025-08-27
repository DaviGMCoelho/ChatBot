import customtkinter as CTk

from src.view.windows.profile_config_interface.profile_config_interface import ProfileConfigInterface

class FrameOptionChats(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, **kwargs):
        super().__init__(master, **kwargs)
        self.front_data = front_data

        self.width = (self.front_data['geometry']['width'] / 3) + 12
        self.height = (self.front_data['geometry']['height'] / 1.141)

        btn_profiledata = CTk.CTkButton(self, text='Perfil', command=self.open_ProfileConfigInterface)
        btn_profiledata.grid(row=0, column=0)

        self.config_interface = None


    def open_ProfileConfigInterface(self):
        if self.config_interface is None or not self.config_interface.winfo_exists():
            self.config_interface = ProfileConfigInterface(master=self, front_data=self.front_data)
            self.config_interface.grab_set()
            self.config_interface.focus()
            self.config_interface.wait_window()
        else:
            self.config_interface.focus()
