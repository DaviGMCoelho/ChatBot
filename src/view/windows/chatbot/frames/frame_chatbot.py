import customtkinter as CTk

from src.controller.chatbot_controller import ChatbotController

from src.view.windows.chatbot.frames.frame_chat_messages import FrameChatMessages
from src.view.windows.chatbot.frames.frame_entry_box import FrameEntryBox

class FrameChatbot(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, chatbot_controller: ChatbotController, **kwargs):
        super().__init__(master, **kwargs)
        self.chatbot_controller = chatbot_controller
        self.front_data = front_data

        self.width = (self.front_data['geometry']['width'] / 3) * 2.0 + 12
        self.height = (self.front_data['geometry']['height'] / 1.141)
        self.frm_chat_messages = FrameChatMessages(self, self.chatbot_controller, fg_color = "#969696", border_color = '#C0C0C0', width = self.width, height = self.height)
        self.frm_chat_messages.pack()
        self.frm_entry_box = FrameEntryBox(self, self.front_data, self.chatbot_controller, self.frm_chat_messages, fg_color = '#878787', border_color = '#878787', width = self.width)
        self.frm_entry_box.pack(pady=5, padx=5)
