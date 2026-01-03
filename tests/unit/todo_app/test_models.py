from datetime import datetime, timedelta
from uuid import UUID, uuid4

import pytest
from pydantic import ValidationError

from src.todo_app.models import TodoItem, TodoStatus

def test_todo_item_creation_valid():
    title = "Test Todo"
    description = "This is a test description."
    todo_item = TodoItem(title=title, description=description)

    assert isinstance(todo_item.id, UUID)
    assert todo_item.title == title
    assert todo_item.description == description
    assert todo_item.status == TodoStatus.PENDING
    assert isinstance(todo_item.created_at, datetime)
    assert isinstance(todo_item.updated_at, datetime)
    assert todo_item.created_at <= todo_item.updated_at # updated_at should be >= created_at
    assert (todo_item.updated_at - todo_item.created_at).total_seconds() < 0.001 # Should be very close

def test_todo_item_creation_no_description():
    title = "Another Todo"
    todo_item = TodoItem(title=title)

    assert isinstance(todo_item.id, UUID)
    assert todo_item.title == title
    assert todo_item.description is None
    assert todo_item.status == TodoStatus.PENDING

def test_todo_item_creation_custom_id():
    custom_id = uuid4()
    todo_item = TodoItem(id=custom_id, title="Custom ID Todo")
    assert todo_item.id == custom_id

def test_todo_item_creation_empty_title_raises_validation_error():
    with pytest.raises(ValidationError):
        TodoItem(title="")

def test_todo_item_creation_long_title_raises_validation_error():
    with pytest.raises(ValidationError):
        TodoItem(title="a" * 257)

def test_todo_item_mark_complete():
    todo_item = TodoItem(title="Complete Me")
    original_updated_at = todo_item.updated_at
    todo_item.mark_complete()

    assert todo_item.status == TodoStatus.COMPLETE
    assert todo_item.updated_at > original_updated_at
    assert datetime.now() - todo_item.updated_at < timedelta(seconds=1) # Check it's recently updated

def test_todo_item_update_title_description():
    todo_item = TodoItem(title="Original Title", description="Original Desc")
    original_updated_at = todo_item.updated_at

    new_title = "New Title"
    new_description = "New Description"
    todo_item.update_title_description(new_title, new_description)

    assert todo_item.title == new_title
    assert todo_item.description == new_description
    assert todo_item.updated_at > original_updated_at

def test_todo_item_update_title_only():
    todo_item = TodoItem(title="Original Title", description="Original Desc")
    original_updated_at = todo_item.updated_at

    new_title = "Updated Title Only"
    todo_item.update_title_description(new_title, None)

    assert todo_item.title == new_title
    assert todo_item.description is None
    assert todo_item.updated_at > original_updated_at
