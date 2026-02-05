import os
from dotenv import load_dotenv
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

load_dotenv()

TOKEN_HF = os.getenv("HF_TOKEN")
TOKEN_TELE = os.getenv("BOT_TOKEN")

llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen2.5-7B-Instruct",
    huggingfacehub_api_token=TOKEN_HF,
    task="text-generation",
    max_new_tokens=800,
    temperature=0.3,
)

chat_model = ChatHuggingFace(llm=llm)