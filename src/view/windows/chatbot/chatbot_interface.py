import customtkinter as CTk

from src.view.windows.chatbot.frames.frame_option_chats import FrameOptionChats
from src.view.windows.chatbot.frames.frame_chatbot import FrameChatbot

#FG_COLOR = "#525151"
#BORDER_COLOR = '#878787'

class ChatbotMainInterface(CTk.CTk):
    def __init__(self, front_data: dict):
        super().__init__()
        self.front_data = front_data
        
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.configure(fg_color = self.front_data['fg_color'])

        self.option_chats_frame = FrameOptionChats(self, self.front_data, fg_color = self.front_data['fg_color'], border_color = self.front_data['border_color'], width=(self.front_data['geometry']['width'] / 3.28))
        self.option_chats_frame.grid(row=0, column=0, padx=(5,0), sticky='nsew')

        self.chatbot_frame = FrameChatbot(self, self.front_data, fg_color = self.front_data['fg_color'], border_color = self.front_data['border_color'])
        self.chatbot_frame.grid(row=0, column=1, padx=(0,5), sticky='nsew')
