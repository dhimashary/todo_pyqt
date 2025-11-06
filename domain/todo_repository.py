from abc import ABC, abstractmethod
from typing import List
from domain.todo_entity import Todo

class TodoRepository(ABC):
    @abstractmethod
    def list(self) -> List[Todo]:
        pass

    @abstractmethod
    def add(self, todo: Todo) -> None:
        pass

    @abstractmethod
    def update(self, todo: Todo) -> None:
        pass

    @abstractmethod
    def delete(self, todo_id: str) -> None:
        pass
