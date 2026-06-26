import logging
from motor.motor_asyncio import AsyncIOMotorClient
import redis.asyncio as aioredis
from config.env import settings

logger = logging.getLogger(__name__)

async def connect_to_mongo():
    """Conectar a MongoDB con configuración mejorada"""
    global mongo_client
    try:
        mongo_client = AsyncIOMotorClient(
            settings.MONGO_URL,
        )

        # Verificar conexión
        await mongo_client.admin.command('ping')
        logger.info("✅ Conectado a MongoDB")

    except Exception as e:
        logger.error(f"❌ Error conectando a MongoDB: {e}")
        raise


async def connect_to_redis():
    """Conectar a Redis con configuración mejorada.

    Soporta dos modos:
    - REDIS_URL definida (ej. Upstash: rediss://...): se usa directamente.
    - REDIS_HOST + REDIS_PORT (local/Memorystore): se construye la URL.
    """
    global redis_client
    try:
        redis_url = getattr(settings, "REDIS_URL", None) or f"redis://{settings.REDIS_HOST}:{settings.REDIS_PORT}"

        # SSL params solo para Upstash (rediss://)
        ssl_params = {"ssl_cert_reqs": None} if redis_url.startswith("rediss://") else {}

        redis_client = await aioredis.from_url(
            redis_url,
            decode_responses=False,
            health_check_interval=60,
            socket_keepalive=True,
            **ssl_params
        )

        await redis_client.ping()
        logger.info("✅ Conectado a Redis")

    except Exception as e:
        logger.error(f"❌ Error conectando a Redis: {e}")
        raise


async def close_mongo_connection():
    """Cerrar conexión MongoDB"""
    if mongo_client:
        mongo_client.close()
        logger.info("❌ Conexión MongoDB cerrada")


async def close_redis_connection():
    """Cerrar conexión Redis"""
    if redis_client:
        await redis_client.close()
        logger.info("❌ Conexión Redis cerrada")

async def get_mongo_client():
    """Obtener cliente MongoDB"""
    return mongo_client

async def get_redis_client():
    """Obtener cliente Redis"""
    return redis_client
