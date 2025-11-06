from PyQt6.QtCore import QObject, pyqtSignal
from domain.todo_entity import Todo

class TodoViewModel(QObject):
    todosChanged = pyqtSignal(list)

    def __init__(self, repo, list_model):
        super().__init__()
        self.repo = repo
        self.list_model = list_model
        self.refresh()

    def refresh(self):
        todos = self.repo.list()
        self.list_model.setTodos(todos)
        self.todosChanged.emit(todos)

    def add(self, title: str):
        if title.strip():
            todo = Todo.create(title)
            self.repo.add(todo)
            self.refresh()

    def toggle(self, todo: Todo):
        todo.completed = not todo.completed
        self.repo.update(todo)
        self.refresh()

    def delete(self, todo: Todo):
        self.repo.delete(todo.id)
        self.refresh()
