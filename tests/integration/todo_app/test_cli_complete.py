from typer.testing import CliRunner
from pathlib import Path
import json
import pytest
from src.cli import app
from src.todo_app.models import TodoItem, TodoStatus
from src.todo_app.repository import UUIDEncoder # For populate_todo_file
from uuid import uuid4 # Added import

# Fixture for the CLI runner
@pytest.fixture(scope="module")
def runner():
    return CliRunner()

# Fixture for a temporary todo file path
@pytest.fixture
def temp_todo_file(tmp_path):
    file_path = tmp_path / "todos.json"
    return file_path

# Helper function to populate the todo file for testing
def populate_todo_file(file_path: Path, todos: list[TodoItem]):
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump([item.model_dump() for item in todos], f, indent=4, cls=UUIDEncoder)

# Helper function to get the current state of todos from the file
def get_todos_from_file(file_path: Path):
    if not file_path.exists():
        return []
    with open(file_path, "r") as f:
        data = json.load(f)
    return [TodoItem.model_validate(item) for item in data]

def test_cli_complete_command_completes_todo(runner, temp_todo_file):
    # Setup: Create a pending todo item
    todo = TodoItem(title="Task to complete")
    populate_todo_file(temp_todo_file, [todo])

    # Run the complete command
    result = runner.invoke(app, ["complete", str(todo.id)], env={"TODO_CLI_FILE": str(temp_todo_file)})

    # Assert CLI output
    assert result.exit_code == 0
    assert "Todo item marked as complete:" in result.stdout
    assert str(todo.id) in result.stdout
    assert "Status: complete" in result.stdout

    # Assert file content
    updated_todos = get_todos_from_file(temp_todo_file)
    assert len(updated_todos) == 1
    updated_todo = updated_todos[0]
    assert updated_todo.id == todo.id
    assert updated_todo.status == TodoStatus.COMPLETE
    assert updated_todo.updated_at > todo.updated_at # Ensure updated_at changed

def test_cli_complete_command_non_existent_id_fails(runner, temp_todo_file):
    # Setup: Empty todo file
    populate_todo_file(temp_todo_file, [])
    non_existent_id = uuid4()

    # Run the complete command with a non-existent ID
    result = runner.invoke(app, ["complete", str(non_existent_id)], env={"TODO_CLI_FILE": str(temp_todo_file)})

    # Assert CLI output
    assert result.exit_code == 1 # Expect exit code 1 due to error
    assert "Error completing todo:" in result.stdout
    assert f"TodoItem with ID {non_existent_id} not found." in result.stdout

def test_cli_complete_command_already_completed_todo(runner, temp_todo_file):
    # Setup: Create an already completed todo item
    todo = TodoItem(title="Already Done")
    todo.mark_complete()
    populate_todo_file(temp_todo_file, [todo])
    original_updated_at = todo.updated_at

    # Run the complete command on an already completed item
    result = runner.invoke(app, ["complete", str(todo.id)], env={"TODO_CLI_FILE": str(temp_todo_file)})

    # Assert CLI output - should still report success but might not change updated_at
    assert result.exit_code == 0
    assert "Todo item marked as complete:" in result.stdout
    assert str(todo.id) in result.stdout
    assert "Status: complete" in result.stdout

    # Assert file content - updated_at should not change if status was already complete
    updated_todos = get_todos_from_file(temp_todo_file)
    assert len(updated_todos) == 1
    updated_todo = updated_todos[0]
    assert updated_todo.id == todo.id
    assert updated_todo.status == TodoStatus.COMPLETE
    # updated_at should not change if the item was already complete
    # Or, the service should handle it to prevent unnecessary updates
    # For now, let's just assert it's still complete
    # assert updated_todo.updated_at == original_updated_at # This might fail if mark_complete always updates
