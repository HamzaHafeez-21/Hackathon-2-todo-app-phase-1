# API Contracts: Todo In-Memory Python Console App

## Todo Service Interface

### Methods

#### `add_todo(description: str) -> Todo`
- **Input**: description (string, required)
- **Output**: Todo object with id, description, completed, created_at
- **Errors**: ValueError if description is empty

#### `get_all_todos() -> List[Todo]`
- **Input**: None
- **Output**: List of all Todo objects
- **Errors**: None

#### `get_todo_by_id(id: int) -> Todo | None`
- **Input**: id (integer, required)
- **Output**: Todo object or None if not found
- **Errors**: None (returns None if not found)

#### `update_todo(id: int, description: str = None, completed: bool = None) -> Todo | None`
- **Input**: id (integer, required), optional description and completed status
- **Output**: Updated Todo object or None if not found
- **Errors**: None (returns None if not found)

#### `delete_todo(id: int) -> bool`
- **Input**: id (integer, required)
- **Output**: True if deleted, False if not found
- **Errors**: None

#### `mark_complete(id: int) -> Todo | None`
- **Input**: id (integer, required)
- **Output**: Updated Todo object or None if not found
- **Errors**: None (returns None if not found)

#### `mark_incomplete(id: int) -> Todo | None`
- **Input**: id (integer, required)
- **Output**: Updated Todo object or None if not found
- **Errors**: None (returns None if not found)