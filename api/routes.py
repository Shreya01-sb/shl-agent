from fastapi import APIRouter
from models.schemas import ChatRequest, ChatResponse
from agent.chat import process_chat

router = APIRouter()


@router.get("/health")
def health():
    return {"status": "ok"}


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    return process_chat(request.messages)