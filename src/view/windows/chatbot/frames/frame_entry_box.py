import customtkinter as CTk

from src.controller.chatbot_controller import ChatbotController

from src.view.popups.ResponsiveDesign import ResponsiveDesign

class FrameEntryBox(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, data_frame, **kwargs):
        super().__init__(master, **kwargs)
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.data_frame = data_frame
        self.front_data = front_data
        
        self.width = (ResponsiveDesign.monitor_width(self) / 3) * 2.0
        self.input_text = CTk.CTkEntry(self, placeholder_text='Pergunte qualquer coisa!', height=40, width=self.width, bg_color = self.front_data['fg_color'])
        self.input_text.grid(row=0, column=0, sticky='nsew')
        self.button_send = CTk.CTkButton(self, height=40, width=40, bg_color = self.front_data['fg_color'], text = 'Send', command=lambda: FrameEntryBox.get_message(self))
        self.button_send.grid(row=0, column=1, sticky='nsew', padx=5)

    def get_message(self):
        user_message = self.input_text.get()
        self.data_frame.add_message_chat(self.data_frame, 'user', user_message) # lento pra aparecer pq só acontece quando executa a função inteira
        chatbot = ChatbotController()
        response = chatbot.send_response(user_message) # Passar thread separada pra melhorar performace / Interrompe a thread principal
        self.data_frame.add_message_chat(self.data_frame, 'assistant', response)
