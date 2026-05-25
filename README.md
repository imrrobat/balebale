# BaleBale

A simple and modern framework for building bots for Bale messenger.

Inspired by aiogram and pyTelegramBotAPI.

if you enjoy this, buy me a coffee :)
https://www.coffeebede.com/mrrobat

![Downloads](https://static.pepy.tech/personalized-badge/balebale?period=total&units=international_system&left_color=black&right_color=green&left_text=Downloads)


---

## Installation

```bash
pip install balebale
```

---

## Simple Echo Bot

```python
from balebale import Bot, Dispatcher
from balebale.Filters import Command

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
- Keyboards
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
