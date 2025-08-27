import customtkinter as CTk

from src.view.popups.ResponsiveDesign import ResponsiveDesign
from src.view.windows.master_window import MasterWindow

class MainWindow(CTk.CTk):
    def __init__(self):
        super().__init__()
        self.title('ChatBot')
        self.width = ResponsiveDesign.monitor_width(self)
        self.height = ResponsiveDesign.monitor_height(self)
        self.geometry_model = {'width': self.width, 'height': self.height}

        self.geometry(f'{self.width}x{self.height}')

        self.front_data = {
            'width_entry': 190, 
            'width_button': 100, 
            'fg_color': 'White', 
            'border_color': 
            'White', 
            'text_color': 'Black', 
            'geometry': self.geometry_model
            }

        main_frame = MasterWindow(self, self.front_data)
        main_frame.pack()
        print('chamei main_frame')
