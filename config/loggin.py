import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
import sys


def setup_logging():
    """Configura el sistema de logging estándar de Python."""
    # Crear carpeta de logs si no existe
    log_path = Path("logs")
    log_path.mkdir(exist_ok=True)

    # Formato de log estándar (para consola y archivo)
    log_format = ("%(asctime)s | %(levelname)s | %(name)s:%(funcName)s:%(lineno)d | %(message)s")
    date_format = "%Y-%m-%d %H:%M:%S"
    formatter = logging.Formatter(log_format, datefmt=date_format)

    # Handler para consola (Cloud Run captura stdout automáticamente)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    # Handler para archivo con rotación (5 MB máx, 3 copias)
    file_handler = RotatingFileHandler("logs/api.log", maxBytes=5 * 1024 * 1024, backupCount=3)
    file_handler.setFormatter(formatter)

    handlers = [console_handler, file_handler]

    # Configurar logger raíz de forma explícita para que los handlers
    # se agreguen siempre, incluso si basicConfig ya fue llamado antes
    # (ej. por uvicorn, langfuse u otras librerías importadas al arranque).
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)
    # Evitar handlers duplicados si setup_logging() se llama más de una vez
    root_logger.handlers.clear()
    for handler in handlers:
        root_logger.addHandler(handler)
