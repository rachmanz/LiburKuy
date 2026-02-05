import html
import re

def format_to_html(text):
    """Mengubah **bold** menjadi <b> HTML Telegram secara aman """
    text = html.escape(text)
    text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
    return text