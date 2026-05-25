class ReplyKeyboard:
    def __init__(self):
        self.rows = []

    def row(self, *buttons):
        self.rows.append([{"text": b} for b in buttons])
        return self

    def build(self):
        return {"keyboard": self.rows, "resize_keyboard": True}

    @staticmethod
    def remove():
        return {"remove_keyboard": True}


class InlineKeyboard:
    def __init__(self):
        self.keyboard = []
        self.current_row = []

    def add_to_row(self, text, val):
        if val.startswith("http"):
            button = {"text": text, "url": val}
        else:
            button = {"text": text, "callback_data": val}

        self.current_row.append(button)
        return self

    def row(self, text, val):
        if self.current_row:
            self.keyboard.append(self.current_row)
            self.current_row = []

        self.add_to_row(text, val)
        self.keyboard.append(self.current_row)
        self.current_row = []
        return self

    def build(self):
        if self.current_row:
            self.keyboard.append(self.current_row)
            self.current_row = []
        return {"inline_keyboard": self.keyboard}
