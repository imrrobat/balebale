# BaleBale

A simple and modern framework for building bots for Bale messenger.

Inspired by aiogram and pyTelegramBotAPI.

---

## Installation

```bash
pip install balebale
```

---

## Simple Echo Bot

```python
from balebot import Bot, Dispatcher
from balebot.filters import Command

bot = Bot("YOUR_TOKEN")
dp = Dispatcher(bot)


@dp.message(Command("start"))
def start(message):
    message.answer("سلام 👋")


@dp.message()
def echo(message):
    message.answer(message.text)


bot.start_polling(dp)
```

---

## Features

- Simple API
- Decorator-based handlers
- Command filters
- Message objects
- Polling support
- Lightweight

---

## Example

```python
@dp.message(Command("start"))
def start(message):

    message.answer("Hello!")
```

---

## Roadmap

- Routers
- FSM
- Middleware
- Async support
- Inline keyboards
- Webhook support

---

## License
MIT
