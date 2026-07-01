import logging

from fastapi import APIRouter

from models.chat import ChatRequest, ChatResponse
from app.api.controller.chat_controller import handle_chat

logger = logging.getLogger(__name__)
message_router = APIRouter()


@message_router.post("/chat", response_model=ChatResponse)
async def send_message(body: ChatRequest):
    result = await handle_chat(body.content, body.session_id)
    return result
