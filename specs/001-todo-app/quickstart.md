# Quickstart: Todo In-Memory Python Console App

## Prerequisites
- Python 3.11 or higher
- No additional dependencies required

## Setup
1. Navigate to the project directory
2. Run the application: `python todo_app/main.py`

## Usage
The application will present a menu with the following options:
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Todo as Complete
6. Exit

## Development
- Main application logic: `todo_app/main.py`
- Data models: `todo_app/models/todo.py`
- Business logic: `todo_app/services/todo_service.py`
- CLI interface: `todo_app/cli/cli_interface.py`

## Testing
Run tests with: `pytest todo_app/tests/`