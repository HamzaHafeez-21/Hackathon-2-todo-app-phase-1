# Data Model: Todo In-Memory Python Console App

## Todo Entity

### Properties
- **id**: Unique identifier (integer or string)
- **description**: Text content of the todo (string)
- **completed**: Boolean status indicating completion (boolean)
- **created_at**: Timestamp of creation (datetime)

### Validations
- description must not be empty or None
- id must be unique within the collection
- completed defaults to False

### State Transitions
- Incomplete (completed=False) → Complete (completed=True)
- Complete (completed=True) → Incomplete (completed=False)

## TodoCollection

### Properties
- **todos**: List/array of Todo entities
- **next_id**: Counter for generating unique IDs

### Operations
- Add a new Todo
- Remove a Todo by ID
- Update a Todo by ID
- Get all Todos
- Get Todo by ID
- Find Todos by completion status

### Validations
- No duplicate IDs
- Operations fail gracefully if Todo ID doesn't exist