class Message:

    def __init__(self, bot, data):

        self.bot = bot
        self.data = data

        self.text = data.get("text")

        chat = data.get("chat", {})

        self.chat_id = chat.get("id")

        user = data.get("from", {})

        self.user_id = user.get("id")
        self.first_name = user.get("first_name")

    def answer(self, text):

        return self.bot.send_message(self.chat_id, text)
