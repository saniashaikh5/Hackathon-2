from unittest.mock import Mock
from typing import List, Optional
from uuid import UUID, uuid4
import pytest
from src.todo_app.models import TodoItem, TodoStatus
from src.todo_app.repository import TodoRepository
from src.todo_app.services import TodoService

@pytest.fixture
def mock_repository():
    return Mock(spec=TodoRepository)

@pytest.fixture
def todo_service(mock_repository):
    return TodoService(repository=mock_repository)

def test_create_todo(todo_service, mock_repository):
    title = "Buy groceries"
    description = "Milk, Eggs, Bread"
    
    # Configure the mock to return a TodoItem when add is called
    # We don't care about the exact item returned by add, as long as it was called
    # The service itself creates the TodoItem before passing it to the repository
    
    returned_todo = todo_service.create_todo(title, description)

    assert isinstance(returned_todo, TodoItem)
    assert returned_todo.title == title
    assert returned_todo.description == description
    assert returned_todo.status == TodoStatus.PENDING
    
    # Verify that the repository's add method was called exactly once
    mock_repository.add.assert_called_once()
    # Verify that the item passed to add has the correct properties
    called_with_todo = mock_repository.add.call_args[0][0]
    assert isinstance(called_with_todo, TodoItem)
    assert called_with_todo.title == title
    assert called_with_todo.description == description
    assert called_with_todo.status == TodoStatus.PENDING

def test_create_todo_no_description(todo_service, mock_repository):
    title = "Read a book"
    
    returned_todo = todo_service.create_todo(title)

    assert isinstance(returned_todo, TodoItem)
    assert returned_todo.title == title
    assert returned_todo.description is None
    
    mock_repository.add.assert_called_once()
    called_with_todo = mock_repository.add.call_args[0][0]
    assert called_with_todo.description is None

def test_get_all_todos(todo_service, mock_repository):
    todo1 = TodoItem(title="Test Todo 1")
    todo2 = TodoItem(title="Test Todo 2")
    mock_repository.get_all.return_value = [todo1, todo2]

    todos = todo_service.get_all_todos()

    mock_repository.get_all.assert_called_once()
    assert len(todos) == 2
    assert todos[0] == todo1
    assert todos[1] == todo2

def test_complete_todo(todo_service, mock_repository):
    todo_id = uuid4()
    mock_todo_item = TodoItem(id=todo_id, title="Task to complete")
    mock_repository.get_by_id.return_value = mock_todo_item

    completed_todo = todo_service.complete_todo(todo_id)

    mock_repository.get_by_id.assert_called_once_with(todo_id)
    mock_repository.update.assert_called_once_with(mock_todo_item)
    assert completed_todo.status == TodoStatus.COMPLETE
    assert completed_todo.updated_at > mock_todo_item.created_at # Ensure updated_at is changed

def test_complete_non_existent_todo_raises_error(todo_service, mock_repository):
    non_existent_id = uuid4()
    mock_repository.get_by_id.return_value = None

    with pytest.raises(ValueError, match=f"TodoItem with ID {non_existent_id} not found."):
        todo_service.complete_todo(non_existent_id)

    mock_repository.get_by_id.assert_called_once_with(non_existent_id)
    mock_repository.update.assert_not_called()

def test_delete_todo(todo_service, mock_repository):
    todo_id = uuid4()
    todo_service.delete_todo(todo_id)

    mock_repository.delete.assert_called_once_with(todo_id)


