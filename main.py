from telegram.ext import ApplicationBuilder, MessageHandler, filters
from config import TOKEN_TELE
from handlers.message_handler import respond_ai

if __name__ == '__main__':
    application = ApplicationBuilder().token(TOKEN_TELE).build()
    
    # Filter text messages only
    application.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), respond_ai))
    
    print("VacaplanAI is running...")
    application.run_polling()