from langchain_community.chat_message_histories import ChatMessageHistory

user_histories = {}
user_terdaftar = set()

def get_user_history(user_id):
    if user_id not in user_histories:
        user_histories[user_id] = ChatMessageHistory()
    return user_histories[user_id]

def is_new_user(user_id):
    if user_id not in user_terdaftar:
        user_terdaftar.add(user_id)
        return True
    return False