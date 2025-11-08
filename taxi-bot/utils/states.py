from telegram.ext import ConversationHandler


class States:
    SELECTING_ROLE = 1
    DRIVER_ENTER_START = 2
    DRIVER_ENTER_END = 3
    PASSENGER_ENTER_START = 4
    PASSENGER_ENTER_END = 5

    END = ConversationHandler.END