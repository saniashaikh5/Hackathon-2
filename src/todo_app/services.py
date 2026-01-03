from typing import List, Optional
from uuid import UUID
from src.todo_app.models import TodoItem
from .repository import TodoRepository


class TodoService:
    def __init__(self, repository: TodoRepository):
        self.repository = repository

    def create_todo(
        self, title: str, description: Optional[str] = None
    ) -> TodoItem:
        todo_item = TodoItem(title=title, description=description)
        self.repository.add(todo_item)
        return todo_item

    def get_all_todos(self) -> List[TodoItem]:
        return self.repository.get_all()

    def get_todo_by_id(self, todo_id: UUID) -> Optional[TodoItem]:
        return self.repository.get_by_id(todo_id)

    def complete_todo(self, todo_id: UUID) -> TodoItem:
        todo_item = self.repository.get_by_id(todo_id)
        if not todo_item:
            raise ValueError(f"TodoItem with ID {todo_id} not found.")
        todo_item.mark_complete()
        self.repository.update(todo_item)
        return todo_item

    def delete_todo(self, todo_id: UUID):
        self.repository.delete(todo_id)
