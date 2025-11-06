from PyQt6.QtCore import Qt, QAbstractListModel, QModelIndex
from domain.todo_entity import Todo

class TodoListModel(QAbstractListModel):
    def __init__(self, todos=None):
        super().__init__()
        self._todos = todos or []

    def data(self, index: QModelIndex, role: int):
        if not index.isValid():
            return None
        todo = self._todos[index.row()]
        if role == Qt.ItemDataRole.DisplayRole:
            return f"{'✅' if todo.completed else '⬜'} {todo.title}"
        return None

    def rowCount(self, parent=QModelIndex()):
        return len(self._todos)

    def setTodos(self, todos):
        self.beginResetModel()
        self._todos = todos
        self.endResetModel()

    def getTodoAt(self, index):
        if 0 <= index < len(self._todos):
            return self._todos[index]
        return None
