import customtkinter as CTk

from src.controller.chatbot_controller import ChatbotController

from src.view.windows.chatbot.bubble_messages.user_bubble import UserBubble
from src.view.windows.chatbot.bubble_messages.bot_bubble import BotBubble

class FrameChatMessages(CTk.CTkScrollableFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.messages = []
        FrameChatMessages.load_message_history(self)

    def load_message_history(self):
        chatbot = ChatbotController()
        history = chatbot.get_message_history()
        for msg in history:
            origin = msg['role']
            content = msg['content']
            FrameChatMessages.add_message_chat(self, self, origin, content)
    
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