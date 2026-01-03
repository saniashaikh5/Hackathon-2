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
    # Ensure the file is empty at the start of each test
    with open(file_path, "w") as f:
        json.dump([], f)
    return file_path

# Helper function to get the current state of todos from the file
def get_todos_from_file(file_path: Path):
    with open(file_path, "r") as f:
        data = json.load(f)
    return [TodoItem.model_validate(item) for item in data]

def test_cli_add_command_creates_todo(runner, temp_todo_file):
    print(f"\nApp commands: {app.registered_commands}") # New diagnostic print
    # Run the add command
    result = runner.invoke(app, ["add", "Buy milk", "--description", "Lactose-free"], env={"TODO_CLI_FILE": str(temp_todo_file)})

    # Assert CLI output
    assert result.exit_code == 0
    assert "Todo added:" in result.stdout
    assert "Title: Buy milk" in result.stdout
    assert "Description: Lactose-free" in result.stdout
    assert "Status: pending" in result.stdout

    # Assert file content
    todos = get_todos_from_file(temp_todo_file)
    assert len(todos) == 1
    todo = todos[0]
    assert todo.title == "Buy milk"
    assert todo.description == "Lactose-free"
    assert todo.status == TodoStatus.PENDING

def test_cli_add_command_no_description(runner, temp_todo_file):
    result = runner.invoke(app, ["add", "Walk the dog"], env={"TODO_CLI_FILE": str(temp_todo_file)})

    assert result.exit_code == 0
    assert "Todo added:" in result.stdout
    assert "Title: Walk the dog" in result.stdout
    assert "Description: None" in result.stdout # Ensure it prints "None" or similar for no description

    todos = get_todos_from_file(temp_todo_file)
    assert len(todos) == 1
    todo = todos[0]
    assert todo.title == "Walk the dog"
    assert todo.description is None
    assert todo.status == TodoStatus.PENDING

def test_cli_add_command_empty_title_fails(runner, temp_todo_file):
    result = runner.invoke(app, ["add", ""], env={"TODO_CLI_FILE": str(temp_todo_file)})
    assert result.exit_code == 1 # Expect exit code 1 due to exception handling
    assert "Error adding todo:" in result.stdout
    assert "String should have at least 1 character" in result.stdout

def test_cli_add_command_long_title_fails(runner, temp_todo_file):
    long_title = "a" * 257
    result = runner.invoke(app, ["add", long_title], env={"TODO_CLI_FILE": str(temp_todo_file)})
    assert result.exit_code == 1 # Expect exit code 1 due to exception handling
    assert "Error adding todo:" in result.stdout
    assert "String should have at most 256 characters" in result.stdout
