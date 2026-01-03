import json
from datetime import datetime
from pathlib import Path
from typing import List, Optional, Dict
from uuid import UUID

from .models import TodoItem


class UUIDEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, UUID):
            return str(obj)
        if isinstance(obj, datetime):  # Added datetime handling
            return obj.isoformat()
        return json.JSONEncoder.default(self, obj)


class TodoRepository:
    def __init__(self, file_path: Path):
        self.file_path = file_path
        self._todo_items: Dict[UUID, TodoItem] = {}
        self._load_from_file()

    def _load_from_file(self):
        if not self.file_path.exists():
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            self._save_to_file()  # Create an empty file
            return

        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                self._todo_items = {
                    UUID(item["id"]): TodoItem.model_validate(item)
                    for item in data
                }
        except json.JSONDecodeError:
            self._todo_items = {}
        except Exception:
            self._todo_items = {}

    def _save_to_file(self):
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(
                [item.model_dump() for item in self._todo_items.values()],
                f,
                indent=4,
                cls=UUIDEncoder,
            )  # Use custom encoder

    def get_all(self) -> List[TodoItem]:
        return list(self._todo_items.values())

    def get_by_id(self, todo_id: UUID) -> Optional[TodoItem]:
        return self._todo_items.get(todo_id)

    def add(self, todo_item: TodoItem):
        if todo_item.id in self._todo_items:
            raise ValueError(
                f"TodoItem with ID {todo_item.id} already exists."
            )
        self._todo_items[todo_item.id] = todo_item
        self._save_to_file()

    def update(self, todo_item: TodoItem):
        if todo_item.id not in self._todo_items:
            raise ValueError(f"TodoItem with ID {todo_item.id} not found.")
        self._todo_items[todo_item.id] = todo_item
        self._save_to_file()

    def delete(self, todo_id: UUID):
        if todo_id not in self._todo_items:
            raise ValueError(f"TodoItem with ID {todo_id} not found.")
        del self._todo_items[todo_id]
        self._save_to_file()
