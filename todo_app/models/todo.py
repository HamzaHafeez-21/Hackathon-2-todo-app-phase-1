"""
Todo model and collection for the in-memory todo application.

This module contains the core data models for the todo application:
- Todo: Represents a single todo item
- TodoCollection: Manages a collection of todos in memory
"""
from datetime import datetime
from typing import List, Optional


class Todo:
    """Represents a single todo item."""

    def __init__(self, id: int, description: str, completed: bool = False):
        """
        Initialize a Todo instance.

        Args:
            id: Unique identifier for the todo
            description: Description of the todo
            completed: Whether the todo is completed (default: False)
        """
        if not description or not description.strip():
            raise ValueError("Todo description cannot be empty")

        self.id = id
        self.description = description.strip()
        self.completed = completed
        self.created_at = datetime.now()

    def __repr__(self):
        """String representation of the Todo."""
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.id}: {self.description}"

    def to_dict(self) -> dict:
        """Convert the Todo to a dictionary representation."""
        return {
            "id": self.id,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at.isoformat()
        }


class TodoCollection:
    """Manages a collection of Todo items in memory."""

    def __init__(self):
        """Initialize an empty TodoCollection."""
        self.todos = {}
        self.next_id = 1

    def add_todo(self, description: str) -> Todo:
        """
        Add a new todo to the collection.

        Args:
            description: Description of the new todo

        Returns:
            The newly created Todo object
        """
        if not description or not description.strip():
            raise ValueError("Todo description cannot be empty")

        todo = Todo(self.next_id, description)
        self.todos[self.next_id] = todo
        self.next_id += 1
        return todo

    def get_todo_by_id(self, id: int) -> Optional[Todo]:
        """
        Get a todo by its ID.

        Args:
            id: ID of the todo to retrieve

        Returns:
            The Todo object if found, None otherwise
        """
        return self.todos.get(id)

    def get_all_todos(self) -> List[Todo]:
        """
        Get all todos in the collection.

        Returns:
            List of all Todo objects
        """
        return list(self.todos.values())

    def update_todo(self, id: int, description: str = None, completed: bool = None) -> Optional[Todo]:
        """
        Update a todo's properties.

        Args:
            id: ID of the todo to update
            description: New description (optional)
            completed: New completion status (optional)

        Returns:
            Updated Todo object if found, None otherwise
        """
        if id not in self.todos:
            return None

        todo = self.todos[id]

        if description is not None:
            if not description or not description.strip():
                raise ValueError("Todo description cannot be empty")
            todo.description = description.strip()

        if completed is not None:
            todo.completed = completed

        return todo

    def delete_todo(self, id: int) -> bool:
        """
        Delete a todo by its ID.

        Args:
            id: ID of the todo to delete

        Returns:
            True if the todo was deleted, False if not found
        """
        if id not in self.todos:
            return False

        del self.todos[id]
        return True

    def mark_complete(self, id: int) -> Optional[Todo]:
        """
        Mark a todo as complete.

        Args:
            id: ID of the todo to mark complete

        Returns:
            Updated Todo object if found, None otherwise
        """
        return self.update_todo(id, completed=True)

    def mark_incomplete(self, id: int) -> Optional[Todo]:
        """
        Mark a todo as incomplete.

        Args:
            id: ID of the todo to mark incomplete

        Returns:
            Updated Todo object if found, None otherwise
        """
        return self.update_todo(id, completed=False)

    def get_todos_by_status(self, completed: bool) -> List[Todo]:
        """
        Get todos by completion status.

        Args:
            completed: Status to filter by

        Returns:
            List of Todo objects with the specified completion status
        """
        return [todo for todo in self.todos.values() if todo.completed == completed]