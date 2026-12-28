from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

chat_with_groq = ChatGroq(
    model=os.getenv("GROQ_LLM_MODEL"), api_key=os.getenv("GROQ_API_KEY"),
)
