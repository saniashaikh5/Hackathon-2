from typer.testing import CliRunner
from pathlib import Path
import json
import pytest
from uuid import uuid4
from src.cli import app
from src.todo_app.models import TodoItem, TodoStatus
from src.todo_app.repository import UUIDEncoder # For populate_todo_file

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
    if not file_path.exists() or file_path.stat().st_size == 0:
        return []
    with open(file_path, "r") as f:
        data = json.load(f)
    return [TodoItem.model_validate(item) for item in data]

def test_cli_delete_command_deletes_todo(runner, temp_todo_file):
    # Setup: Create some todo items
    todo1 = TodoItem(title="Task One")
    todo2 = TodoItem(title="Task Two")
    populate_todo_file(temp_todo_file, [todo1, todo2])

    # Run the delete command
    result = runner.invoke(app, ["delete", str(todo1.id)], env={"TODO_CLI_FILE": str(temp_todo_file)})

    # Assert CLI output
    assert result.exit_code == 0
    assert "Todo item deleted:" in result.stdout
    assert str(todo1.id) in result.stdout

    # Assert file content
    remaining_todos = get_todos_from_file(temp_todo_file)
    assert len(remaining_todos) == 1
    assert remaining_todos[0].id == todo2.id

def test_cli_delete_command_non_existent_id_fails(runner, temp_todo_file):
    # Setup: Empty todo file
    populate_todo_file(temp_todo_file, [])
    non_existent_id = uuid4()

    # Run the delete command with a non-existent ID
    result = runner.invoke(app, ["delete", str(non_existent_id)], env={"TODO_CLI_FILE": str(temp_todo_file)})

    # Assert CLI output
    assert result.exit_code == 1 # Expect exit code 1 due to error
    assert "Error deleting todo:" in result.stdout
    assert f"TodoItem with ID {non_existent_id} not found." in result.stdout

def test_cli_delete_command_with_invalid_uuid_fails(runner, temp_todo_file):
    # Setup: Empty todo file
    populate_todo_file(temp_todo_file, [])
    invalid_id = "not-a-valid-uuid"

    # Run the delete command with an invalid ID
    result = runner.invoke(app, ["delete", invalid_id], env={"TODO_CLI_FILE": str(temp_todo_file)})

    # Assert CLI output
    assert result.exit_code == 1 # Expect exit code 1 due to error
    assert "Error deleting todo:" in result.stdout
    assert "invalid UUID" in result.stdout or "badly formed hexadecimal UUID string" in result.stdout
