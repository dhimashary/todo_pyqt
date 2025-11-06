from dataclasses import dataclass
from datetime import datetime
import uuid

@dataclass
class Todo:
    id: str
    title: str
    completed: bool = False
    created_at: datetime = datetime.now()

    @staticmethod
    def create(title: str) -> "Todo":
        return Todo(id=str(uuid.uuid4()), title=title)
