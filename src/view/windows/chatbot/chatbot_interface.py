import customtkinter as CTk

from src.controller.user_controller import UserController
from src.controller.chatbot_controller import ChatbotController
from src.view.windows.chatbot.bubble_messages.bot_bubble import BotBubble
from src.view.windows.chatbot.bubble_messages.user_bubble import UserBubble
from src.view.windows.profile_config_interface import ProfileConfigInterface

class FrameChatMessages(CTk.CTkScrollableFrame):
    def __init__(self, master, chatbot_controller: ChatbotController, **kwargs):
        super().__init__(master, **kwargs)
        self.chatbot_controller = chatbot_controller
        self.messages = []

    def load_message_history(self):
        self.clear_messages()
        history = self.chatbot_controller.get_message_history()
        for msg in history:
            self.add_message_chat(self, msg['role'], msg['content'])

    def add_message_chat(self, message_frame, role, message):
        self.messages.append(message)
        if role == 'user':
            bubble = UserBubble(message_frame, message)
            bubble.pack(anchor="e", padx=10, pady=2)
        elif role == 'assistant':
            bubble = BotBubble(message_frame, message)
            bubble.pack(anchor="w", padx=10, pady=2)
        else:
            print(f'role: {role} \n message: {message}')

        self.after(10, lambda: self._parent_canvas.yview_moveto(1.0)) # Scroll automático
        self.update_idletasks()

    def clear_messages(self):
        for widget in self.winfo_children():
            widget.destroy()
        self.messages = []

class FrameEntryBox(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, chatbot_controller: ChatbotController, frame_chat: FrameChatMessages, **kwargs):
        super().__init__(master, **kwargs)
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.frame_chat = frame_chat
        self.front_data = front_data
        self.chatbot_controller = chatbot_controller
        self.width = (self.front_data['geometry']['width'] / 3) * 2.0

        self.input_text = CTk.CTkEntry(self,
                                    placeholder_text='Pergunte qualquer coisa!',
                                    height=40, width=self.width,
                                    bg_color = self.front_data['fg_color'])
        self.input_text.grid(row=0, column=0, sticky='nsew')

        self.button_send = CTk.CTkButton(self,
                                        height=40,
                                        width=40,
                                        bg_color = self.front_data['fg_color'],
                                        text = 'Send',
                                        command= self.get_message)
        self.button_send.grid(row=0, column=1, sticky='nsew', padx=5)

    def get_message(self):
        user_message = self.input_text.get()
        self.frame_chat.add_message_chat(self.frame_chat, 'user', user_message) # lento pra aparecer pq só acontece quando executa a função inteira
        response = self.chatbot_controller.send_response(user_message) # Passar thread separada pra melhorar performace / Interrompe a thread principal
        self.frame_chat.add_message_chat(self.frame_chat, 'assistant', response)


class FrameChatbot(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, chatbot_controller: ChatbotController, **kwargs):
        super().__init__(master, **kwargs)
        self.chatbot_controller = chatbot_controller
        self.front_data = front_data
        self.width = (self.front_data['geometry']['width'] / 3) * 2.0 + 12
        self.height = self.front_data['geometry']['height'] / 1.141

        self.frm_chat_messages = FrameChatMessages(self,
                                                self.chatbot_controller,
                                                fg_color = "#969696",
                                                border_color = '#C0C0C0',
                                                width = self.width,
                                                height = self.height)
        self.frm_chat_messages.pack()
        self.frm_entry_box = FrameEntryBox(self,
                                        self.front_data,
                                        self.chatbot_controller,
                                        self.frm_chat_messages,
                                        fg_color = '#878787',
                                        border_color = '#878787',
                                        width = self.width)
        self.frm_entry_box.pack(pady=5, padx=5)


class FrameOptionChats(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, user_controller: UserController, chatbot_controller: ChatbotController, **kwargs):
        super().__init__(master, **kwargs)
        self.front_data = front_data
        self.user_controller = user_controller
        self.chatbot_controller = chatbot_controller

        self.width = (self.front_data['geometry']['width'] / 3) + 12
        self.height = self.front_data['geometry']['height'] / 1.141

        btn_profiledata = CTk.CTkButton(self, text='Perfil', command=self.open_profile_config)
        btn_profiledata.grid(row=0, column=0)

        self.config_interface = None

    def open_profile_config(self):
        if self.config_interface is None or not self.config_interface.winfo_exists():
            self.config_interface = ProfileConfigInterface(master=self, user_controller=self.user_controller, chatbot_controller=self.chatbot_controller, front_data=self.front_data)
            self.config_interface.grab_set()
            self.config_interface.focus()
            self.config_interface.wait_window()
        else:
            self.config_interface.focus()


class ChatbotMainInterface(CTk.CTkFrame):
    def __init__(self, master, front_data: dict, user_controller: UserController, chatbot_controller: ChatbotController, **kwargs):
        super().__init__(master, **kwargs)
        self.front_data = front_data
        self.user_controller = user_controller
        self.chatbot_controller = chatbot_controller
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.configure(fg_color = self.front_data['fg_color'])

        self.option_chats_frame = FrameOptionChats(self,
                                                self.front_data,
                                                self.user_controller,
                                                self.chatbot_controller,
                                                fg_color = self.front_data['fg_color'],
                                                border_color = self.front_data['border_color'],
                                                width= self.front_data['geometry']['width'] / 3.28)
        self.option_chats_frame.grid(row=0, column=0, padx=(5,0), pady=(5), sticky='nsew')

        self.chatbot_frame = FrameChatbot(self,
                                        self.front_data,
                                        self.chatbot_controller,
                                        fg_color = self.front_data['fg_color'],
                                        border_color = self.front_data['border_color'])
        self.chatbot_frame.grid(row=0, column=1, padx=(0,5), pady=(5), sticky='nsew')
