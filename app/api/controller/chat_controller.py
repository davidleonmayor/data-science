import json
import logging
from uuid import uuid4

from app.api.services import session_service, openai_service
from app.function_calling import TOOLS, AVAILABLE_FUNCTIONS

logger = logging.getLogger(__name__)

ERROR_MESSAGE = "This doesn't work properly, try again more late"


async def handle_chat(content: str, session_id: str | None) -> dict:
    sid = "54e2c2a0-7836-45fe-8155-91584c02b415" # session_id or str(uuid4())

    try:
        conversation = await session_service.load(sid)
        conversation.append({"role": "user", "content": content})

        # 1. Primera llamada CON tools disponibles
        message = await openai_service.ask(conversation, tools=TOOLS)

        # 2. ¿El modelo DECIDIÓ ejecutar una función?
        #    message.tool_calls viene con datos SOLO si el modelo lo creyó necesario.
        #    (Es el equivalente en Chat Completions de `item.type == "function_call"`.)
        if message.tool_calls:
            conversation.append(openai_service.tool_call_to_dict(message))

            # Pueden ser MUCHAS tool_calls en una sola respuesta → las recorremos todas
            for tool_call in message.tool_calls:
                fn_name = tool_call.function.name

                # 3. Validar que el nombre exista entre las funciones disponibles
                fn = AVAILABLE_FUNCTIONS.get(fn_name)
                if fn:
                    args = json.loads(tool_call.function.arguments)
                    result = fn(args)
                    logger.info("Función ejecutada: %s → %s", fn_name, result)
                else:
                    result = json.dumps({"error": f"Función desconocida: {fn_name}"})
                    logger.warning("Función desconocida solicitada: %s", fn_name)

                # 4. Devolver el resultado de la función al modelo
                conversation.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result,
                })

            # 5. Segunda llamada SIN tools → el modelo responde texto y NO puede
            #    volver a llamar la función (evita el bucle infinito)
            message = await openai_service.ask(conversation, tools=None)

        # 6. La respuesta del modelo se almacena como "assistant" (es un turno de
        #    diálogo, NO una instrucción). Así el modelo recuerda lo que ya dijo
        #    y no vuelve a preguntar lo que ya sabe.
        assistant_content = message.content or ""
        conversation.append({"role": "developer", "content": assistant_content})

        await session_service.save(sid, conversation)

        return {"content": assistant_content, "session_id": sid, "role": "developer"}

    except Exception:
        logger.exception("handle_chat falló [session=%s]", sid)
        return {"content": ERROR_MESSAGE, "session_id": sid, "role": "developer"}
