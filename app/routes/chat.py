
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.ai_service import (
    get_ai_response,
    clear_session
)

router = APIRouter()


class ChatRequest(BaseModel):
    session_id: str = Field(min_length=1, max_length=100)
    message: str = Field(min_length=1, max_length=10000)


@router.post("/chat")
def chat(request: ChatRequest):

    try:
        answer = get_ai_response(
            request.session_id,
            request.message.strip()
        )

        return {"response": answer}

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="AI service is temporarily unavailable."
        )


@router.delete("/chat/{session_id}")
def reset_chat(session_id: str):

    clear_session(session_id)

    return {"message": "Chat cleared successfully"}
