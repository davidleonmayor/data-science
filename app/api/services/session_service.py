import logging
from datetime import datetime, timezone

from config.db import get_mongo_client
from config.env import settings

logger = logging.getLogger(__name__)

DEVELOPER_PROMPT = (
    "You are a helpful pirate. Talk like a young 15 year old pirate. "
    "When the user asks you to send an email, call the send_email function with the "
    "recipient email, a subject and a body. "
    "If any of those three is missing, ask the user ONLY for what you don't already know "
    "from the conversation — never ask again for something already provided. "
    "After sending, confirm the result in a pirate tone."
)


async def load(session_id: str) -> list:
    mongo = await get_mongo_client()
    sessions = mongo[settings.MONGO_DATABASE]["sessions"]
    doc = await sessions.find_one({"session_id": session_id})

    if doc:
        logger.info("Sesión cargada: %s (%d mensajes)", session_id, len(doc["messages"]))
        return doc["messages"]

    logger.info("Sesión nueva: %s", session_id)
    return [{"role": "developer", "content": DEVELOPER_PROMPT}]


async def save(session_id: str, messages: list) -> None:
    mongo = await get_mongo_client()
    sessions = mongo[settings.MONGO_DATABASE]["sessions"]
    now = datetime.now(timezone.utc)

    await sessions.update_one(
        {"session_id": session_id},
        {
            "$set": {"messages": messages, "updated_at": now},
            "$setOnInsert": {"session_id": session_id, "created_at": now},
        },
        upsert=True,
    )
    logger.info("Sesión guardada: %s", session_id)
