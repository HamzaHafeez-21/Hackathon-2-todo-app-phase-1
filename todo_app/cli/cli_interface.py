"""
Command-line interface for the todo application.

This module provides the user interface layer that handles
user input and displays information to the user.
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from services.todo_service import TodoService


class CLIInterface:
    """Command-line interface for the todo application."""

    def __init__(self):
        """Initialize the CLI interface with a todo service."""
        self.service = TodoService()

    def display_menu(self):
        """Display the main menu options to the user."""
        print("\n" + "="*40)
        print("TODO APPLICATION")
        print("="*40)
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Update Todo")
        print("4. Delete Todo")
        print("5. Mark Todo as Complete")
        print("6. Mark Todo as Incomplete")
        print("7. Exit")
        print("="*40)

    def get_user_choice(self) -> str:
        """
        Get the user's menu choice.

        Returns:
            The user's choice as a string
        """
        return input("Enter your choice (1-7): ").strip()

    def add_todo(self):
        """Handle adding a new todo."""
        description = input("Enter todo description: ").strip()

        if not description:
            print("Error: Todo description cannot be empty.")
            return

        try:
            todo = self.service.add_todo(description)
            print(f"✓ Todo added successfully! ID: {todo.id}")
        except ValueError as e:
            print(f"Error: {e}")

    def view_todos(self):
        """Handle viewing all todos."""
        todos = self.service.get_all_todos()

        if not todos:
            print("\nNo todos found.")
            return

        print("\nYour Todos:")
        print("-" * 50)
        for todo in todos:
            status = "✓" if todo.completed else "○"
            print(f"{status} [{todo.id}] {todo.description}")
        print("-" * 50)

    def update_todo(self):
        """Handle updating a todo."""
        try:
            todo_id = int(input("Enter todo ID to update: "))
        except ValueError:
            print("Error: Please enter a valid todo ID (number).")
            return

        # Check if the todo exists
        todo = self.service.get_todo_by_id(todo_id)
        if not todo:
            print(f"Error: Todo with ID {todo_id} not found.")
            return

        print(f"Current todo: {todo.description}")
        new_description = input("Enter new description (leave blank to keep current): ").strip()

        # Only update if the user provided a new description
        if new_description:
            try:
                updated_todo = self.service.update_todo(todo_id, description=new_description)
                print(f"✓ Todo updated successfully!")
            except ValueError as e:
                print(f"Error: {e}")
        else:
            print("No changes made.")

    def delete_todo(self):
        """Handle deleting a todo."""
        try:
            todo_id = int(input("Enter todo ID to delete: "))
        except ValueError:
            print("Error: Please enter a valid todo ID (number).")
            return

        # Check if the todo exists
        todo = self.service.get_todo_by_id(todo_id)
        if not todo:
            print(f"Error: Todo with ID {todo_id} not found.")
            return

        confirm = input(f"Are you sure you want to delete '{todo.description}'? (y/N): ").strip().lower()
        if confirm in ['y', 'yes']:
            if self.service.delete_todo(todo_id):
                print(f"✓ Todo with ID {todo_id} deleted successfully!")
            else:
                print(f"Error: Could not delete todo with ID {todo_id}.")
        else:
            print("Deletion cancelled.")

    def mark_complete(self):
        """Handle marking a todo as complete."""
        try:
            todo_id = int(input("Enter todo ID to mark as complete: "))
        except ValueError:
            print("Error: Please enter a valid todo ID (number).")
            return

        # Check if the todo exists
        todo = self.service.get_todo_by_id(todo_id)
        if not todo:
            print(f"Error: Todo with ID {todo_id} not found.")
            return

        if self.service.mark_complete(todo_id):
            print(f"✓ Todo with ID {todo_id} marked as complete!")
        else:
            print(f"Error: Could not mark todo with ID {todo_id} as complete.")

    def mark_incomplete(self):
        """Handle marking a todo as incomplete."""
        try:
            todo_id = int(input("Enter todo ID to mark as incomplete: "))
        except ValueError:
            print("Error: Please enter a valid todo ID (number).")
            return

        # Check if the todo exists
        todo = self.service.get_todo_by_id(todo_id)
        if not todo:
            print(f"Error: Todo with ID {todo_id} not found.")
            return

        if self.service.mark_incomplete(todo_id):
            print(f"✓ Todo with ID {todo_id} marked as incomplete!")
        else:
            print(f"Error: Could not mark todo with ID {todo_id} as incomplete.")

    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo Application!")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == '1':
                self.add_todo()
            elif choice == '2':
                self.view_todos()
            elif choice == '3':
                self.update_todo()
            elif choice == '4':
                self.delete_todo()
            elif choice == '5':
                self.mark_complete()
            elif choice == '6':
                self.mark_incomplete()
            elif choice == '7':
                print("Thank you for using the Todo Application. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 7.")

            # Pause to let user see the result before showing menu again
            input("\nPress Enter to continue...")