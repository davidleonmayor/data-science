import re
import json
import logging

logger = logging.getLogger(__name__)


# ─────────────────────────────────────────────────────────────
# 1. LA TOOL — mismo formato (Chat Completions) que contact.py
# ─────────────────────────────────────────────────────────────
TOOL_DEFINITION = {
    "type": "function",
    "function": {
        "name": "send_email",
        "description": "Send an email message to a recipient.",
        "parameters": {
            "type": "object",
            "properties": {
                "email": {
                    "type": "string",
                    "description": "Recipient email address, e.g. johndoe@gmail.com",
                },
                "subject": {
                    "type": "string",
                    "description": "The subject line of the email",
                },
                "body": {
                    "type": "string",
                    "description": "The plain-text body of the email",
                },
            },
            "required": ["email", "subject", "body"],
        },
    },
}


# ─────────────────────────────────────────────────────────────
# 2. VALIDACIÓN auxiliar
# ─────────────────────────────────────────────────────────────
_EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


# ─────────────────────────────────────────────────────────────
# 3. LA FUNCIÓN — recibe (arguments: dict), igual que contact.py.
#    Su nombre coincide con TOOL_DEFINITION["function"]["name"].
# ─────────────────────────────────────────────────────────────
def send_email(arguments: dict) -> str:
    email = arguments.get("email", "").strip()
    subject = arguments.get("subject", "").strip()
    body = arguments.get("body", "").strip()

    if not _EMAIL_REGEX.match(email):
        return json.dumps({"success": False, "error": f"'{email}' no es un email válido"})
    if not subject:
        return json.dumps({"success": False, "error": "El asunto no puede estar vacío"})
    if not body:
        return json.dumps({"success": False, "error": "El cuerpo no puede estar vacío"})

    # Envío simulado — sin entrega real, ideal para aprender function calling.
    logger.info("[SIMULATED] Email a %s | Asunto: %s", email, subject)
    return json.dumps({"success": True, "message": "Enviado..."})


# ─────────────────────────────────────────────────────────────
# 4. MAPEO nombre → función.
# ─────────────────────────────────────────────────────────────
AVAILABLE_FUNCTIONS = {
    "send_email": send_email,
}


# Lista de tools lista para pasar a OpenAI
TOOLS = [TOOL_DEFINITION]
