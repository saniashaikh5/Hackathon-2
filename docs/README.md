# Todo CLI Application - User Guide

This guide provides instructions on how to use the Todo CLI application to manage your tasks.

## Commands

### `add <title> [--description <description>]`
Adds a new todo item.

-   `<title>` (required): The title of your todo item.
-   `--description <description>` (optional): A detailed description for your todo item.

**Examples:**
```bash
python src/cli.py add "Buy groceries" --description "Milk, eggs, and bread"
python src/cli.py add "Finish project report"
```

### `list`
Lists all your todo items.

**Example:**
```bash
python src/cli.py list
```

**Output:**
```
Todo Items:
- ID: a1b2c3d4-e5f6-7890-1234-567890abcdef
  Title: Buy groceries
  Description: Milk, eggs, and bread
  Status: pending
---
- ID: f0e9d8c7-b6a5-4321-fedc-ba9876543210
  Title: Finish project report
  Description: None
  Status: complete
---
```

### `complete <todo-id>`
Marks a specific todo item as complete.

-   `<todo-id>` (required): The unique ID of the todo item you want to mark as complete. You can get this ID from the `list` command output.

**Example:**
```bash
python src/cli.py complete a1b2c3d4-e5f6-7890-1234-567890abcdef
```

### `delete <todo-id>`
Deletes a specific todo item.

-   `<todo-id>` (required): The unique ID of the todo item you want to delete. You can get this ID from the `list` command output.

**Example:**
```bash
python src/cli.py delete f0e9d8c7-b6a5-4321-fedc-ba9876543210
```
