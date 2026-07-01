import logging

from openai import AsyncOpenAI

from config.env import settings

logger = logging.getLogger(__name__)

OPENAI_MODEL = "gpt-5.4-nano"

_client: AsyncOpenAI | None = None


def get_client() -> AsyncOpenAI:
    global _client
    if _client is None:
        _client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY.get_secret_value())
    return _client


async def ask(messages: list, tools: list | None = None):
    """
    Llamada cruda al modelo. Devuelve el message de OpenAI (puede traer tool_calls).
    Si tools es None, el modelo NO puede invocar funciones → solo responde texto.
    """
    client = get_client()
    kwargs = {"model": OPENAI_MODEL, "messages": messages}
    if tools:
        kwargs["tools"] = tools
        kwargs["tool_choice"] = "auto"

    response = await client.chat.completions.create(**kwargs)
    return response.choices[0].message


def tool_call_to_dict(message) -> dict:
    """Convierte el message con tool_calls a dict serializable para MongoDB."""
    return {
        "role": "assistant",
        "content": message.content,
        "tool_calls": [
            {
                "id": tc.id,
                "type": tc.type,
                "function": {"name": tc.function.name, "arguments": tc.function.arguments},
            }
            for tc in message.tool_calls
        ],
    }
