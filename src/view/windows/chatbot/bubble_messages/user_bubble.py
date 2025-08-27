from src.view.windows.chatbot.bubble_messages.base_bubble import BaseBubble

class UserBubble(BaseBubble):
    def __init__(self, master, content, **kwargs):
        super().__init__(master, content, **kwargs)
        self.configure(fg_color='green')
        self.content.configure(anchor='e')
