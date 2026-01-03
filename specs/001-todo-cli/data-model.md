# Data Model: Todo Item

This document defines the structure of the "Todo Item" entity, derived from `specs/001-todo-cli/spec.md`.

## Entity: Todo Item

Represents a single task the user needs to manage.

### Attributes:

*   `id`:
    *   **Type**: String (UUID) or Integer (auto-incrementing)
    *   **Description**: Unique identifier for the todo item.
    *   **Notes**: Must be unique across all todo items.
*   `title`:
    *   **Type**: String
    *   **Description**: A concise summary of the todo item.
    *   **Constraints**: Mandatory, non-empty.
*   `description`:
    *   **Type**: String
    *   **Description**: Optional detailed explanation of the todo item.
    *   **Constraints**: Optional.
*   `status`:
    *   **Type**: Enum (String)
    *   **Values**: "pending", "complete"
    *   **Description**: Current state of the todo item.
    *   **Default**: "pending" on creation.
*   `created_at`:
    *   **Type**: Datetime
    *   **Description**: Timestamp when the todo item was created.
    *   **Notes**: Automatically set on creation, immutable.
*   `updated_at`:
    *   **Type**: Datetime
    *   **Description**: Timestamp when the todo item was last modified.
    *   **Notes**: Automatically updated on modification.

## Relationships:

*   None (for Phase I, single-user, independent todo items).
