
import logging

from fastapi import APIRouter, Depends, Request, BackgroundTasks

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/chat")
async def send_message(
    request: Request,
    #background_tasks: BackgroundTasks,
):
    return "Working..."

@router.get("/index")
async def get_message():
    return "ok"