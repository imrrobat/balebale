import time
from .Types import Message


def start_polling(bot, dp):

    offset = 0

    while True:

        updates = bot.request("getUpdates", {"offset": offset, "timeout": 20})

        for upd in updates.get("result", []):

            offset = upd["update_id"] + 1

            msg = upd.get("message")

            if not msg:
                continue

            message = Message(msg)

            dp.process(message)

        time.sleep(1)
