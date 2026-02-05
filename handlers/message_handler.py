from telegram import Update
from telegram.ext import ContextTypes
from database.memory import get_user_history, is_new_user
from services.ai_services import get_ai_response
from utils import format_to_html

async def respond_ai(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_text = update.message.text
    
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")

    salam = ""
    if is_new_user(user_id):
        salam = "<b>Halo, saya VacaplanAI! Saya siap rekomendasi trip untuk kamu.</b>\n\n"

    history = get_user_history(user_id)

    try:
        jawaban_raw = await get_ai_response(user_text, history)
        
        # Update Memori
        history.add_user_message(user_text)
        history.add_ai_message(jawaban_raw)

        final_text = salam + format_to_html(jawaban_raw)
        await update.message.reply_text(final_text, parse_mode='HTML')

    except Exception as e:
        print(f"Error: {e}")
        await update.message.reply_text("Duh, server lagi penuh. Coba lagi ya!")