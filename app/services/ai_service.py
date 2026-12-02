
import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

load_dotenv()

llm = ChatGroq(
    model_name="openai/gpt-oss-120b",
    temperature=0.6,
    api_key=os.getenv("GROQ_API_KEY")
)

SYSTEM_MESSAGE = SystemMessage(
    content="You are a helpful, intelligent and friendly AI Assistant. "
            "Give clear, accurate and easy-to-understand answers."
)

# Temporary conversation storage
chat_sessions = {}


def get_ai_response(session_id: str, user_message: str):

    if session_id not in chat_sessions:
        chat_sessions[session_id] = [SYSTEM_MESSAGE]

    messages = chat_sessions[session_id]

    messages.append(HumanMessage(content=user_message))

    try:
        response = llm.invoke(messages)

        messages.append(AIMessage(content=response.content))

        return response.content

    except Exception:
        messages.pop()
        raise


def clear_session(session_id: str):
    chat_sessions.pop(session_id, None)
