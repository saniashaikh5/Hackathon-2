# Quickstart Guide

This guide provides basic instructions for setting up the development environment for this project.

## Prerequisites

- Python 3.13
- `pip` for package management
- `git` for version control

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
    - **Windows**:
      ```powershell
      .\.venv\Scripts\Activate.ps1
      ```
    - **macOS/Linux**:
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
