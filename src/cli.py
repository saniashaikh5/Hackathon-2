from pathlib import Path
from typing import Optional
import os
from uuid import UUID

import typer
from rich.console import Console  # Reintroduce rich import
from rich.text import Text  # For colored output

from src.todo_app.repository import TodoRepository
from src.todo_app.services import TodoService
from pydantic import ValidationError # Import Pydantic's ValidationError
from src.todo_app.models import TodoStatus # Import TodoStatus here

app = typer.Typer()
console = Console()  # Reintroduce rich console object


@app.callback()
def main(ctx: typer.Context):
    """
    Manage your todo items.
    """
    pass  # This function will be called for the main app,
    # but does nothing by itself


# Dependency Injection for TodoService
def get_todo_service() -> TodoService:
    # Use environment variable for testability,
    # fallback to user home or current directory
    todo_file_env = os.getenv("TODO_CLI_FILE")
    if todo_file_env:
        todo_file_path = Path(todo_file_env)
    else:
        todo_file_path = Path.home() / ".todo_cli_data.json"
        if not todo_file_path.exists():
            # Fallback to current directory
            todo_file_path = Path("./.todo_cli_data.json")

    repository = TodoRepository(todo_file_path)
    return TodoService(repository)


@app.command()
def add(
    title: str,
    description: Optional[str] = None,
):
    """
    Adds a new todo item.
    """
    service = get_todo_service()
    try:
        todo_item = service.create_todo(title=title, description=description)
        console.print(Text("Todo added:", style="green"))
        console.print(f"  ID: {todo_item.id}")
        console.print(f"  Title: {todo_item.title}")
        console.print(
            "  Description: "
            f"{todo_item.description if todo_item.description else 'None'}"
        )
        console.print(f"  Status: {todo_item.status.value}")
    except ValidationError as e:
        console.print(
            Text("Error adding todo: Invalid input data.", style="red")
        )
        for error in e.errors():
            console.print(
                Text(f"  - {error['loc'][0]}: {error['msg']}", style="red")
            )
        raise typer.Exit(code=1)
    except Exception as e:
        console.print(
            Text(
                f"An unexpected error occurred while adding todo: {e}",
                style="red",
            )
        )
        raise typer.Exit(code=1)


@app.command()
def list():
    """
    Lists all todo items.
    """
    service = get_todo_service()
    try:
        todos = service.get_all_todos()
        if not todos:
            console.print(Text("No todo items found.", style="yellow"))
            return

        console.print(Text("Todo Items:", style="cyan"))
        for todo in todos:
            status_style = (
                "green" if todo.status == TodoStatus.COMPLETE else "yellow"
            )
            console.print(f"- ID: {todo.id}")
            console.print(f"  Title: {todo.title}")
            console.print(
                "  Description: "
                f"{todo.description if todo.description else 'None'}"
            )
            console.print(
                f"  Status: {Text(todo.status.value, style=status_style)}"
            )
            console.print(
                Text("---", style="dim")
            )  # Separator for readability
    except Exception as e:
        console.print(
            Text(
                f"An unexpected error occurred while listing todos: {e}",
                style="red",
            )
        )
        raise typer.Exit(code=1)


@app.command()
def complete(
    todo_id: str = typer.Argument(
        ...,
        help="The ID of the todo item to mark as complete.",
    ),
):
    """
    Marks a todo item as complete.
    """
    service = get_todo_service()
    try:
        completed_todo = service.complete_todo(todo_id=UUID(todo_id))
        console.print(Text("Todo item marked as complete:", style="green"))
        console.print(f"  ID: {completed_todo.id}")
        console.print(f"  Title: {completed_todo.title}")
        console.print(
            f"  Status: {Text(completed_todo.status.value, style='green')}"
        )
    except ValueError as e:
        console.print(Text(f"Error completing todo: {e}", style="red"))
        raise typer.Exit(code=1)
    except Exception as e:
        console.print(Text(f"An unexpected error occurred: {e}", style="red"))
        raise typer.Exit(code=1)


@app.command()
def delete(
    todo_id: str = typer.Argument(
        ...,
        help="The ID of the todo item to delete.",
    ),
):
    """
    Deletes a todo item.
    """
    service = get_todo_service()
    try:
        service.delete_todo(todo_id=UUID(todo_id))
        console.print(Text(f"Todo item {todo_id} deleted.", style="green"))
    except ValueError as e:
        console.print(Text(f"Error deleting todo: {e}", style="red"))
        raise typer.Exit(code=1)
    except Exception as e:
        console.print(Text(f"An unexpected error occurred: {e}", style="red"))
        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()
