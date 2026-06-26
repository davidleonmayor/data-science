from dataclasses import dataclass
from datetime import datetime
from typing import Optional, List, Dict, Any
from zoneinfo import ZoneInfo

TZ_MADRID = ZoneInfo("Europe/Madrid")

@dataclass
class Message:
    #tokens: int = 0
    message_id: Optional[int] = None  # ID consecutivo
    content: str = ""
    message_type: str = None
    message_role: str = "user" # 'user', 'assistant, 'system'
    timestamp: Optional[datetime] = None

    def to_dict(self):
        return {
            "message_id": self.message_id,
            "content": self.content,
            "tokens": self.tokens,
            "message_type": self.message_type,
            "message_role": self.message_role,
            "timestamp": self.timestamp or datetime.now(TZ_MADRID),
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Message':
        # Manejar la conversión del timestamp
        timestamp = data.get('timestamp')
        if timestamp is not None and isinstance(timestamp, str):
            try:
                # Intentar diferentes formatos
                timestamp = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
            except ValueError:
                try:
                    timestamp = datetime.strptime(timestamp, '%Y-%m-%d %H:%M:%S.%f')
                except ValueError:
                    try:
                        timestamp = datetime.strptime(timestamp, '%Y-%m-%d %H:%M:%S')
                    except ValueError:
                        timestamp = None

        return cls(
            message_id=data.get('message_id'),
            content=data['content'],
            tokens=data['tokens'] if 'tokens' in data else 0,
            message_type=data['message_type'],
            message_role=data['message_role'],
            timestamp=timestamp,
        )