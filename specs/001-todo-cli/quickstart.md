# Quickstart Guide: Todo CLI Application (Phase I)

This guide provides basic instructions for setting up the development environment and running the Todo CLI Application (Phase I).

## Prerequisites

-   Python 3.13
-   `pip` for package management
-   `git` for version control

## Setup Instructions

1.  **Clone the Repository**:
    ```bash
    git clone <repository-url>
    cd <repository-name>
    ```

2.  **Create a Virtual Environment**:
    It is highly recommended to use a virtual environment to manage project dependencies.
    ```bash
    python -m venv .venv
    ```

3.  **Activate the Virtual Environment**:
    -   **Windows**:
        ```powershell
        .\.venv\Scripts\Activate.ps1
        ```
    -   **macOS/Linux**:
        ```bash
        source .venv/bin/activate
        ```

4.  **Install Dependencies**:
    (Note: A `requirements.txt` file will be created as dependencies are added.)
    ```bash
    pip install -r requirements.txt
    ```

5.  **Run Tests**:
    The project uses `pytest` for testing.
    ```bash
    pytest
    ```

## Running the Application

To run the Todo CLI application, ensure your virtual environment is active and execute the main CLI script.

### Available Commands:

-   **Add a new todo item**:
    ```bash
    python src/cli.py add "Buy groceries" --description "Milk, eggs, and bread"
    ```
-   **List all todo items**:
    ```bash
    python src/cli.py list
    ```
-   **Mark a todo item as complete**:
    (Replace `<todo-id>` with the actual ID from the `list` command output)
    ```bash
    python src/cli.py complete <todo-id>
    ```
-   **Delete a todo item**:
    (Replace `<todo-id>` with the actual ID from the `list` command output)
    ```bash
    python src/cli.py delete <todo-id>
    ```
