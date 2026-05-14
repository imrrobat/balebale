class Dispatcher:

    def __init__(self, bot):

        self.bot = bot
        self.handlers = []

    def message(self, *filters):

        def decorator(func):

            self.handlers.append((filters, func))

            return func

        return decorator

    def process(self, message):

        for filters, handler in self.handlers:

            if not filters:
                handler(message)
                return

            passed = True

            for f in filters:
                if not f.check(message):
                    passed = False
                    break

            if passed:
                handler(message)
                return
