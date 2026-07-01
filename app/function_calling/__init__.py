"""Registro central de call-functions.

Cada módulo de este paquete expone `TOOLS` y `AVAILABLE_FUNCTIONS`.
Acá los unimos en un solo registro listo para pasar a OpenAI.
"""
from . import send_email

# Agregá acá cada call-function nueva → se registra sola. Es así de fácil.
_MODULES = [
    send_email,
]

# Todas las tools juntas → para openai_service.ask(conversation, tools=TOOLS)
TOOLS = [tool for mod in _MODULES for tool in mod.TOOLS]

# Mapeo nombre → función → para ejecutar la que el modelo pida
AVAILABLE_FUNCTIONS = {
    name: fn
    for mod in _MODULES
    for name, fn in mod.AVAILABLE_FUNCTIONS.items()
}
