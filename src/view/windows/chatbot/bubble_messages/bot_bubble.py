from src.view.windows.chatbot.bubble_messages.base_bubble import BaseBubble

class BotBubble(BaseBubble):
    def __init__(self, master, content, **kwargs):
        super().__init__(master, content, **kwargs)
        self.configure(fg_color='light gray')
        self.content.configure(anchor='w')
