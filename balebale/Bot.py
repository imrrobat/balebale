import json
import time
from urllib.request import urlopen, Request
from .Types import Message


class Bot:
    def __init__(self, token):
        self.token = token
        self.api = f"https://tapi.bale.ai/bot{token}"

    def request(self, method, data=None):

        url = f"{self.api}/{method}"

        try:
            if data is not None:
                body = json.dumps(data).encode("utf-8")

                req = Request(
                    url,
                    data=body,
                    headers={"Content-Type": "application/json"},
                )
            else:
                req = Request(url)

            with urlopen(req, timeout=30) as r:
                return json.loads(r.read())

        except Exception as e:
            print(f"Request Error [{method}]:", e)
            return None

    def send_message(self, chat_id, text):

        return self.request(
            "sendMessage",
            {
                "chat_id": chat_id,
                "text": text,
            },
        )

    def delete_webhook(self):
        return self.request("deleteWebhook")

    def start_polling(self, dp, skip_updates=True):

        self.delete_webhook()

        if skip_updates:
            self.request("getUpdates", {"offset": 999999999})

        offset = 0

        print("Bot Started")

        while True:

            try:

                updates = self.request(
                    "getUpdates",
                    {
                        "offset": offset,
                        "limit": 100,
                        "timeout": 20,
                    },
                )

                if not updates or not updates.get("ok"):
                    time.sleep(1)
                    continue

                for upd in updates.get("result", []):

                    offset = upd["update_id"] + 1

                    msg = upd.get("message")

                    if not msg:
                        continue

                    message = Message(self, msg)

                    dp.process(message)

            except Exception as e:

                print("Polling Error:", e)
                time.sleep(5)
