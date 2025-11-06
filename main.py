import sys
from PyQt6.QtWidgets import QApplication
from data.todo_memory_repository import InMemoryTodoRepository
from presentation.todo_viewmodel import TodoViewModel
from presentation.todo_qt_model import TodoListModel
from ui.todo_view import TodoView

def main():
    app = QApplication(sys.argv)

    repo = InMemoryTodoRepository()
    list_model = TodoListModel()
    viewmodel = TodoViewModel(repo, list_model)
    view = TodoView(viewmodel)

    view.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
