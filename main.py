import os
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from config.loggin import setup_logging
from config.db import connect_to_mongo
from config.db import close_mongo_connection

from app.api.v1.chat_router import router as chat_router

setup_logging()
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # STARTUP
    logger.info("Conectando a Mongo")
    #await connect_to_mongo()
    logger.info("Mongo conectado correctamente.")

    yield

    # SHUTDOWN
    logger.info("Cerrando recursos...")
    #await close_mongo_connection()
    logger.info("Recursos cerrados.")


app = FastAPI(
    title="Webhook API",
    lifespan=lifespan,
)

# Routes
app.include_router(chat_router, tags=["CHAT"])


@app.get("/health", tags=["OPS"])
async def health():
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 8000)),
    )