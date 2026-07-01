import re
import json
import logging

from email_validator import validate_email, EmailNotValidError

logger = logging.getLogger(__name__)


# ─────────────────────────────────────────────────────────────
# 1. LA TOOL — la definición que OpenAI ve y decide invocar
# ─────────────────────────────────────────────────────────────
TOOL_DEFINITION = {
    "type": "function",
    "function": {
        "name": "save_contact_info",
        "description": (
            "Validates and saves the user's email and Colombian phone number. "
            "Call this once the user has provided BOTH their email AND phone number."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "email": {
                    "type": "string",
                    "description": "User's email address (e.g. user@example.com)",
                },
                "phone": {
                    "type": "string",
                    "description": (
                        "Colombian mobile number — 10 digits starting with 3, "
                        "with or without +57 prefix (e.g. 3001234567 or +57 300 123 4567)"
                    ),
                },
            },
            "required": ["email", "phone"],
        },
    },
}


# ─────────────────────────────────────────────────────────────
# 2. VALIDACIÓN auxiliar
# ─────────────────────────────────────────────────────────────
_COLOMBIAN_MOBILE = re.compile(r"^3\d{9}$")


def _parse_phone(raw: str) -> str | None:
    cleaned = re.sub(r"[\s\-\(\)\.]+", "", raw)
    if cleaned.startswith("+57"):
        cleaned = cleaned[3:]
    elif cleaned.startswith("57") and len(cleaned) == 12:
        cleaned = cleaned[2:]
    return cleaned if _COLOMBIAN_MOBILE.match(cleaned) else None


# ─────────────────────────────────────────────────────────────
# 3. LA FUNCIÓN — lo que la app ejecuta cuando OpenAI llama la tool.
#    Su nombre coincide con TOOL_DEFINITION["function"]["name"].
# ─────────────────────────────────────────────────────────────
def save_contact_info(arguments: dict) -> str:
    email_raw = arguments.get("email", "").strip()
    phone_raw = arguments.get("phone", "").strip()
    errors = []

    try:
        email = validate_email(email_raw, check_deliverability=False).normalized
    except EmailNotValidError as exc:
        email = None
        errors.append(f"Email inválido: {exc}")

    phone = _parse_phone(phone_raw)
    if not phone:
        errors.append(
            "Teléfono inválido. Debe ser un número colombiano de 10 dígitos "
            "que empiece en 3 (ej: 3001234567 o +57 300 123 4567)."
        )

    if errors:
        logger.warning("Validación fallida: %s", errors)
        return json.dumps({"success": False, "errors": errors})

    logger.info("Contacto validado — email=%s phone=%s", email, phone)
    return json.dumps({"success": True, "email": email, "phone": phone})


# ─────────────────────────────────────────────────────────────
# 4. MAPEO nombre → función.
#    La app busca acá por el nombre que OpenAI devuelve en el tool_call.
# ─────────────────────────────────────────────────────────────
AVAILABLE_FUNCTIONS = {
    "save_contact_info": save_contact_info,
}


# Lista de tools lista para pasar a OpenAI
TOOLS = [TOOL_DEFINITION]
