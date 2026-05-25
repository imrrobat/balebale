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
        self.username = user.get("username")

    def answer(self, text, reply_markup=None):
        return self.bot.send_message(self.chat_id, text, reply_markup=reply_markup)


class CallbackQuery:
    def __init__(self, bot, data):
        self.bot = bot
        self.data = data

        self.callback_data = data.get("data")

        user = data.get("from", {})
        self.user_id = user.get("id")
        self.first_name = user.get("first_name")

        self.message = Message(bot, data.get("message", {}))

        self.chat_id = self.message.chat_id

    def answer(self, text, reply_markup=None):
        return self.bot.send_message(self.chat_id, text, reply_markup=reply_markup)
