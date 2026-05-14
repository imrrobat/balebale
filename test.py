from balebale import Bot, Dispatcher, Types
from balebale.Filters import Command

bot = Bot("TOKEN_HERE")
dp = Dispatcher(bot)


@dp.message(Command("start"))
def start(message: Types.Message):

    message.answer("سلام 👋\nهرچی بفرستی اکو می‌کنم")


@dp.message()
def echo(message: Types.Message):
    message.answer(message.text)


if __name__ == "__main__":
    bot.start_polling(dp)
