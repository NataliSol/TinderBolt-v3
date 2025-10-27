from telegram.ext import ApplicationBuilder, MessageHandler, filters, CallbackQueryHandler, CommandHandler
from gpt import *
from util import *

TOKEN = "8234861687:AAGG-QLFUAeWDvF_fD-DpYXVReBHoQ4qpYw"


# --- Команда /start ---
async def start(update, context):
    # await send_photo(update, context, "avatar_main")
    # await send_text(update, context, "Привіт користувач")
    msg = load_message("main")
    await send_text(update, context, msg)


# --- Обработка обычных сообщений ---
async def hello(update, context):
    # await send_text(update, context, "hello " + update.message.text)
    await send_text_buttons(update, context, "Hello " + update.message.text, {
        "start": "START",
        "stop": "STOP",
    })


# --- Обработка нажатий на кнопки ---
async def buttons_handler(update, context):
    query = update.callback_query
    data = query.data

    if data == "start":
        await send_text(update, context, "Started ✅")
    elif data == "stop":
        await send_text(update, context, "Stopped ⛔")




# --- Запуск бота ---
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, hello))
app.add_handler(CallbackQueryHandler(buttons_handler))

app.run_polling()
