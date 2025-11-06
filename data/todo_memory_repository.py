from typing import List
from domain.todo_entity import Todo
from domain.todo_repository import TodoRepository

class InMemoryTodoRepository(TodoRepository):
    def __init__(self):
        self._todos: List[Todo] = []

    def list(self) -> List[Todo]:
        return list(self._todos)

    def add(self, todo: Todo) -> None:
        self._todos.append(todo)

    def update(self, todo: Todo) -> None:
        for i, t in enumerate(self._todos):
            if t.id == todo.id:
                self._todos[i] = todo
                break

    def delete(self, todo_id: str) -> None:
        self._todos = [t for t in self._todos if t.id != todo_id]
