# Data Model: Todo App Foundation & Task Creation

## Task Entity

### Attributes
- **id** (integer): Unique identifier for the task, auto-generated using an incrementing counter
- **title** (string): Required title of the task, cannot be empty
- **description** (string): Optional description of the task, can be empty
- **completed** (boolean): Flag indicating whether the task is completed, defaults to false

### Validation Rules
- Title must be provided (not empty or None)
- ID must be unique within the application session
- ID must be a positive integer

### State Transitions
- New task: `completed = false` (default)
- (Future phases may include transitions to completed state)

### Relationships
- No relationships with other entities in this phase

## In-Memory Storage Structure

### Task Collection
- **Primary Storage**: Python list of Task objects for maintaining order
- **Index Storage**: Python dictionary mapping task IDs to Task objects for efficient lookup
- **ID Counter**: Integer variable to track the next available ID

### Storage Operations
- **Add Task**: Append to list, add to dictionary index, increment ID counter
- **Get All Tasks**: Return the list of all Task objects
- **Get Task by ID**: Use dictionary index for O(1) lookup