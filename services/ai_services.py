from langchain_core.messages import SystemMessage, HumanMessage
from config import chat_model

SYSTEM_PROMPT = SystemMessage(content=(
    "Kamu adalah VacaplanAI, asisten ahli pariwisata dunia. "
    "1. Lokasi akurat. 2. Gunakan **bold** untuk poin penting. "
    "3. Estimasi harga dalam Rupiah. 4. Singkat & padat. "
    "5. Tanyakan lokasi asal jika belum tahu."
))

async def get_ai_response(user_text, history):
    # Ambil 6 pesan terakhir
    past_messages = history.messages[-6:]
    messages = [SYSTEM_PROMPT] + past_messages + [HumanMessage(content=user_text)]
    
    response = chat_model.invoke(messages)
    return response.content