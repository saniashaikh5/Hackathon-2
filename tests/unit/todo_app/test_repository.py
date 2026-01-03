import json
from pathlib import Path
from uuid import uuid4

import pytest

from src.todo_app.models import TodoItem
from src.todo_app.repository import TodoRepository, UUIDEncoder

# Use a temporary directory for testing the repository
@pytest.fixture
def temp_repo_file(tmp_path):
    return tmp_path / "test_todos.json"

@pytest.fixture
def repo(temp_repo_file):
    return TodoRepository(temp_repo_file)

def test_repository_initialization(repo, temp_repo_file):
    assert repo.file_path == temp_repo_file
    assert not repo.get_all() # Should be empty initially

def test_repository_add_todo_item(repo, temp_repo_file):
    todo_item = TodoItem(title="Test Todo")
    repo.add(todo_item)

    assert len(repo.get_all()) == 1
    assert repo.get_by_id(todo_item.id) == todo_item

    # Verify content in the file
    with open(temp_repo_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
        assert len(data) == 1
        assert data[0]['id'] == str(todo_item.id)
        assert data[0]['title'] == "Test Todo"

def test_repository_add_duplicate_id_raises_error(repo):
    todo_item1 = TodoItem(title="Test Todo 1")
    repo.add(todo_item1)

    with pytest.raises(ValueError, match=f"TodoItem with ID {todo_item1.id} already exists."):
        repo.add(todo_item1) # Try to add the same item again

def test_repository_load_from_existing_file(repo, temp_repo_file):
    # Manually create a file with some data
    existing_todo = TodoItem(title="Existing Todo")
    with open(temp_repo_file, 'w', encoding='utf-8') as f:
        json.dump([existing_todo.model_dump()], f, indent=4, cls=UUIDEncoder)

    # Create a new repository instance to load from this file
    new_repo = TodoRepository(temp_repo_file)
    assert len(new_repo.get_all()) == 1
    assert new_repo.get_by_id(existing_todo.id) == existing_todo

def test_repository_load_from_corrupted_file(temp_repo_file):
    with open(temp_repo_file, 'w', encoding='utf-8') as f:
        f.write("this is not valid json")

    repo = TodoRepository(temp_repo_file)
    assert not repo.get_all() # Should handle error and return empty

def test_repository_get_all_todo_items(repo):
    todo1 = TodoItem(title="Todo 1")
    todo2 = TodoItem(title="Todo 2")
    repo.add(todo1)
    repo.add(todo2)

    all_todos = repo.get_all()
    assert len(all_todos) == 2
    assert todo1 in all_todos
    assert todo2 in all_todos

    # Ensure order is not guaranteed by default, but items are present
    assert set(item.id for item in all_todos) == {todo1.id, todo2.id}

def test_repository_update_todo_item(repo):
    todo = TodoItem(title="Original Title")
    repo.add(todo)

    updated_title = "Updated Title"
    updated_description = "Updated Description"
    todo.update_title_description(updated_title, updated_description)

    repo.update(todo)

    retrieved_todo = repo.get_by_id(todo.id)
    assert retrieved_todo.title == updated_title
    assert retrieved_todo.description == updated_description
    assert retrieved_todo.updated_at > todo.created_at # Ensure updated_at changed

def test_repository_update_non_existent_todo_item_raises_error(repo):
    non_existent_id = uuid4()
    todo = TodoItem(id=non_existent_id, title="Non Existent")
    
    with pytest.raises(ValueError, match=f"TodoItem with ID {non_existent_id} not found."):
        repo.update(todo)

def test_repository_delete_todo_item(repo):
    todo1 = TodoItem(title="Todo 1")
    todo2 = TodoItem(title="Todo 2")
    repo.add(todo1)
    repo.add(todo2)

    repo.delete(todo1.id)
    
    assert len(repo.get_all()) == 1
    assert repo.get_by_id(todo1.id) is None
    assert repo.get_by_id(todo2.id) == todo2

    # Verify content in the file
    with open(repo.file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        assert len(data) == 1
        assert data[0]['id'] == str(todo2.id)

def test_repository_delete_non_existent_todo_item_raises_error(repo):
    non_existent_id = uuid4()
    with pytest.raises(ValueError, match=f"TodoItem with ID {non_existent_id} not found."):
        repo.delete(non_existent_id)


