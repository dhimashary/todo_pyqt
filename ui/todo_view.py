from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QListView, QPushButton, QLineEdit, QMessageBox
from PyQt6.QtCore import Qt

class TodoView(QWidget):
    def __init__(self, viewmodel):
        super().__init__()
        self.viewmodel = viewmodel
        self.init_ui()
        self.connect_signals()

    def init_ui(self):
        self.setWindowTitle("Reactive Todo App - PyQt6 Clean Architecture")
        self.resize(400, 400)

        self.input = QLineEdit()
        self.input.setPlaceholderText("Enter new todo...")

        self.btn_add = QPushButton("Add")
        self.btn_delete = QPushButton("Delete Selected")
        self.btn_toggle = QPushButton("Toggle Completed")

        self.list_view = QListView()
        self.list_view.setModel(self.viewmodel.list_model)

        top_layout = QHBoxLayout()
        top_layout.addWidget(self.input)
        top_layout.addWidget(self.btn_add)

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.btn_toggle)
        btn_layout.addWidget(self.btn_delete)

        layout = QVBoxLayout()
        layout.addLayout(top_layout)
        layout.addWidget(self.list_view)
        layout.addLayout(btn_layout)

        self.setLayout(layout)

    def connect_signals(self):
        self.btn_add.clicked.connect(self.add_todo)
        self.btn_delete.clicked.connect(self.delete_selected)
        self.btn_toggle.clicked.connect(self.toggle_selected)

    def get_selected_todo(self):
        index = self.list_view.currentIndex().row()
        return self.viewmodel.list_model.getTodoAt(index)

    def add_todo(self):
        title = self.input.text()
        self.viewmodel.add(title)
        self.input.clear()

    def delete_selected(self):
        todo = self.get_selected_todo()
        if todo:
            self.viewmodel.delete(todo)
        else:
            QMessageBox.warning(self, "No selection", "Please select a todo to delete.")

    def toggle_selected(self):
        todo = self.get_selected_todo()
        if todo:
            self.viewmodel.toggle(todo)
        else:
            QMessageBox.warning(self, "No selection", "Please select a todo to toggle.")
