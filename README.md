# Todo In-Memory Python Console App

A simple command-line todo application that runs fully in memory with no persistence to files or databases.

## Features

- Add new todo items
- View all todo items with completion status
- Update todo descriptions
- Delete todo items
- Mark todos as complete/incomplete
- All data stored in memory only

## Requirements

- Python 3.11 or higher

## Setup

1. Clone or download the repository
2. Navigate to the project directory
3. Install dependencies (optional, only needed for testing):
   ```bash
   pip install -r todo_app/requirements.txt
   ```

## Usage

Run the application:
```bash
python todo_app/main.py
```

The application will present a menu with the following options:
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Todo as Complete
6. Mark Todo as Incomplete
7. Exit

## Project Structure

```
todo_app/
├── main.py              # Main application entry point
├── models/
│   └── todo.py          # Todo entity and collection
├── services/
│   └── todo_service.py  # Business logic for todo operations
├── cli/
│   └── cli_interface.py # Command-line interface
└── requirements.txt     # Dependencies
```

## Architecture

- **models/**: Contains the core data models (Todo, TodoCollection)
- **services/**: Contains the business logic (TodoService)
- **cli/**: Contains the user interface layer
- All data is stored in memory only with no persistence

## Testing

To run tests (if pytest is installed):
```bash
python -m pytest todo_app/tests/
```

## License

This project is open source and available under the MIT License.