
from fastapi import APIRouter

from app.schemas.chat import ChatRequest, ChatResponse
from app.ai.llm.client import generate_response

router = APIRouter()


@router.post("/chat/test", response_model=ChatResponse, tags=["Chat"])
def chat_test(request: ChatRequest):
    answer = generate_response(request.message)
    return ChatResponse(answer=answer)
