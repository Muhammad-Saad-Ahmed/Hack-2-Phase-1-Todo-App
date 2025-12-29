# CLI Contract: CRUD Operations

This document defines the command-line interface for the new CRUD and state management operations.

## Command Overview

| Command      | Description                                  |
|--------------|----------------------------------------------|
| `update`     | Updates the title and/or description of a task. |
| `delete`     | Deletes a task by its ID.                    |
| `complete`   | Marks a task as complete.                    |
| `uncomplete` | Marks a task as incomplete.                  |

---

## 1. `update`

Updates an existing task.

### Syntax
```
python main.py update <id> [--title "<new_title>"] [--description "<new_description>"]
```

### Arguments & Options

| Name            | Type    | Description                                  | Required |
|-----------------|---------|----------------------------------------------|----------|
| `id`            | Integer | The ID of the task to update.                | Yes      |
| `--title`       | String  | The new title for the task.                  | No       |
| `--description` | String  | The new description for the task.            | No       |

*Note: At least one of `--title` or `--description` must be provided.*

### Success Output
```
Task <id> updated successfully.
```

### Error Output
```
Error: Task with ID <id> not found.
Error: You must provide a new title or description.
```

---

## 2. `delete`

Deletes an existing task.

### Syntax
```
python main.py delete <id>
```

### Arguments

| Name   | Type    | Description                   | Required |
|--------|---------|-------------------------------|----------|
| `id`   | Integer | The ID of the task to delete. | Yes      |

### Success Output
```
Task <id> deleted successfully.
```

### Error Output
```
Error: Task with ID <id> not found.
```

---

## 3. `complete`

Marks a task as complete.

### Syntax
```
python main.py complete <id>
```

### Arguments

| Name   | Type    | Description                          | Required |
|--------|---------|--------------------------------------|----------|
| `id`   | Integer | The ID of the task to mark as complete. | Yes      |

### Success Output
```
Task <id> marked as complete.
```

### Error Output
```
Error: Task with ID <id> not found.
Error: Task <id> is already complete.
```
---

## 4. `uncomplete`

Marks a task as incomplete.

### Syntax
```
python main.py uncomplete <id>
```

### Arguments

| Name   | Type    | Description                            | Required |
|--------|---------|----------------------------------------|----------|
| `id`   | Integer | The ID of the task to mark as incomplete. | Yes      |

### Success Output
```
Task <id> marked as incomplete.
```

### Error Output
```
Error: Task with ID <id> not found.
Error: Task <id> is already incomplete.
```
