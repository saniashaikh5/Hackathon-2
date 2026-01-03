from datetime import datetime
from enum import Enum
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class TodoStatus(str, Enum):
    PENDING = "pending"
    COMPLETE = "complete"


class TodoItem(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    title: str = Field(min_length=1, max_length=256)
    description: Optional[str] = None
    status: TodoStatus = TodoStatus.PENDING
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)

    def mark_complete(self):
        self.status = TodoStatus.COMPLETE
        self.updated_at = datetime.now()

    def update_title_description(self, title: str, description: Optional[str]):
        self.title = title
        self.description = description
        self.updated_at = datetime.now()
