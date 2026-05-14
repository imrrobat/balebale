class Keyboard:

    def __init__(self):
        self.rows = []

    def row(self, *buttons):
        self.rows.append([{"text": b} for b in buttons])
        return self

    def build(self):
        return {"keyboard": self.rows, "resize_keyboard": True}
