# Chat API — Cheat Sheet

FastAPI + MongoDB + OpenAI chat backend.

---

## Stack Startup

```bash
# 1. MongoDB en Docker (ya corriendo en contenedor e1f0d354965c)
docker start e1f0d354965c

# 2. API local
python main.py
# → http://localhost:8000
```

Verificar que todo esté vivo:

```bash
curl http://localhost:8000/health
# {"status":"ok"}

docker exec e1f0d354965c mongosh --eval "db.adminCommand('ping')"
# { ok: 1 }
```

---

## Endpoints

| Método | Ruta      | Estado           |
| ------ | --------- | ---------------- |
| `GET`  | `/health` | ✅ listo         |
| `GET`  | `/index`  | ✅ listo (stub)  |
| `POST` | `/chat`   | 🚧 en desarrollo |

```bash
# Test /chat
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"content": "Hola", "message_role": "user"}'
```

---

## DTOs — Flujo de datos

```
Cliente → [Input DTO] → Controller → [DB Document] → MongoDB
                                          ↓
Cliente ← [Output DTO] ←────────────────────────────────────
```

### Input DTO (lo que recibe la API del cliente)

```python
# Lo que el cliente manda en el body del POST /chat
{
  "content": "string",        # requerido
  "message_role": "user"      # opcional, default: "user"
}
```

### DB Document (lo que guarda en MongoDB)

```python
# Lo que Motor inserta en la colección "messages"
{
  "_id": ObjectId("..."),     # auto-generado por MongoDB
  "message_id": 1,            # consecutivo manual (o usar _id)
  "content": "string",
  "message_role": "user",     # 'user' | 'assistant' | 'system'
  "timestamp": ISODate(...)   # UTC recomendado
}
```

### Output DTO (lo que devuelve la API al cliente)

```python
# Lo que el endpoint retorna en la respuesta
{
  "id": "objectid-string",    # _id convertido a string
  "content": "string",
  "message_role": "user",
  "timestamp": "2026-06-29T10:00:00Z"
}
```

---

## Modelo actual — `models/message.py`

```python
Message(
  message_id: Optional[int]   # ⚠️ manual, no auto-increment
  content: str                 # ✅
  message_role: str            # ✅ 'user' | 'assistant' | 'system'
  timestamp: Optional[datetime] # ⚠️ zona horaria Madrid, Mongo usa UTC
)
```

**`to_dict()`** → genera el documento para insertar en Mongo  
**`from_dict()`** → reconstruye el objeto desde un doc de Mongo

> ⚠️ El campo `_id` que genera MongoDB no está mapeado al modelo.
> Para buscarlo después necesitás capturar el `inserted_id` del resultado de `insert_one()`.

---

## Variables de entorno (`.env`)

```env
PORT=8000
MONGO_URL=mongodb://admin:devpassword123@localhost:27017/chatdb?authSource=admin
MONGO_DATABASE=chatdb
OPENAI_API_KEY=sk-...
```

> `MONGO_URL` usa `localhost` para desarrollo local.
> Cambiá `localhost` → `mongodb` si corrés la app dentro de Docker Compose.

# Test flow work

```env
docker exec -it e1f0d354965c mongosh \
  "mongodb://admin:devpassword123@localhost:27017/chatdb?authSource=admin"
```

```env
db.sessions.find().pretty()
```

```env
db.sessions.findOne({ session_id: "TU-UUID" })
```
