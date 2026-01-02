"""
Todo service layer for the in-memory todo application.

This module contains the business logic for todo operations,
implementing the API contracts defined in the planning phase.
"""
from typing import List, Optional
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models.todo import Todo, TodoCollection


class TodoService:
    """Business logic layer for todo operations."""

    def __init__(self):
        """Initialize the TodoService with an in-memory collection."""
        self.collection = TodoCollection()

    def add_todo(self, description: str) -> Todo:
        """
        Add a new todo to the collection.

        Args:
            description: Description of the new todo

        Returns:
            The newly created Todo object

        Raises:
            ValueError: If description is empty
        """
        return self.collection.add_todo(description)

    def get_all_todos(self) -> List[Todo]:
        """
        Get all todos in the collection.

        Returns:
            List of all Todo objects
        """
        return self.collection.get_all_todos()

    def get_todo_by_id(self, id: int) -> Optional[Todo]:
        """
        Get a todo by its ID.

        Args:
            id: ID of the todo to retrieve

        Returns:
            The Todo object if found, None otherwise
        """
        return self.collection.get_todo_by_id(id)

    def update_todo(self, id: int, description: str = None, completed: bool = None) -> Optional[Todo]:
        """
        Update a todo's properties.

        Args:
            id: ID of the todo to update
            description: New description (optional)
            completed: New completion status (optional)

        Returns:
            Updated Todo object if found, None otherwise

        Raises:
            ValueError: If description is empty
        """
        return self.collection.update_todo(id, description, completed)

    def delete_todo(self, id: int) -> bool:
        """
        Delete a todo by its ID.

        Args:
            id: ID of the todo to delete

        Returns:
            True if the todo was deleted, False if not found
        """
        return self.collection.delete_todo(id)

    def mark_complete(self, id: int) -> Optional[Todo]:
        """
        Mark a todo as complete.

        Args:
            id: ID of the todo to mark complete

        Returns:
            Updated Todo object if found, None otherwise
        """
        return self.collection.mark_complete(id)

    def mark_incomplete(self, id: int) -> Optional[Todo]:
        """
        Mark a todo as incomplete.

        Args:
            id: ID of the todo to mark incomplete

        Returns:
            Updated Todo object if found, None otherwise
        """
        return self.collection.mark_incomplete(id)