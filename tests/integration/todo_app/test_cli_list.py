from typer.testing import CliRunner
from pathlib import Path
import json
import pytest
from src.cli import app  # Assuming your Typer app instance is named 'app' in src/cli.py
from src.todo_app.models import TodoItem, TodoStatus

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
    from src.todo_app.repository import UUIDEncoder # Import here to avoid circular dependency
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump([item.model_dump() for item in todos], f, indent=4, cls=UUIDEncoder)

def test_cli_list_command_no_todos(runner, temp_todo_file):
    # Ensure the file is empty
    populate_todo_file(temp_todo_file, [])
    result = runner.invoke(app, ["list"], env={"TODO_CLI_FILE": str(temp_todo_file)})

    assert result.exit_code == 0
    assert "No todo items found." in result.stdout

def test_cli_list_command_with_todos(runner, temp_todo_file):
    todo1 = TodoItem(title="Task One", description="Description for task one")
    todo2 = TodoItem(title="Task Two")
    populate_todo_file(temp_todo_file, [todo1, todo2])

    result = runner.invoke(app, ["list"], env={"TODO_CLI_FILE": str(temp_todo_file)})

    assert result.exit_code == 0
    assert "Todo Items:" in result.stdout
    assert str(todo1.id) in result.stdout
    assert todo1.title in result.stdout
    assert todo1.description in result.stdout
    assert todo1.status.value in result.stdout

    assert str(todo2.id) in result.stdout
    assert todo2.title in result.stdout
    assert "Description: None" in result.stdout # Should explicitly show None if no description
    assert todo2.status.value in result.stdout

def test_cli_list_command_with_completed_todo(runner, temp_todo_file):
    todo_completed = TodoItem(title="Completed Task")
    todo_completed.mark_complete()
    populate_todo_file(temp_todo_file, [todo_completed])

    result = runner.invoke(app, ["list"], env={"TODO_CLI_FILE": str(temp_todo_file)})

    assert result.exit_code == 0
    assert "Todo Items:" in result.stdout
    assert str(todo_completed.id) in result.stdout
    assert todo_completed.title in result.stdout
    assert todo_completed.status.value == "complete"
