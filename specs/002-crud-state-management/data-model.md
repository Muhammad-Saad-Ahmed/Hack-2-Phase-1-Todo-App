# Data Model: Task

This document defines the data structure for the core entity in the Todo application.

## Entity: Task

Represents a single to-do item that users can create and manage.

### Attributes

| Attribute     | Type     | Description                            | Constraints                                   |
|---------------|----------|----------------------------------------|-----------------------------------------------|
| `id`          | Integer  | A unique identifier for the task.      | Required, Unique, System-generated            |
| `title`       | String   | A brief summary of the task.           | Required, Non-empty                           |
| `description` | String   | A more detailed description of the task. | Optional                                      |
| `status`      | String   | The current completion status of the task. | Required, Enum ('incomplete', 'complete'), Defaults to 'incomplete' |

### State Transitions

The `status` attribute of a `Task` entity supports the following transitions:

1.  **incomplete** → **complete**
    - **Trigger**: User marks an incomplete task as complete.
    - **Action**: The `status` field is updated from 'incomplete' to 'complete'.

2.  **complete** → **incomplete**
    - **Trigger**: User marks a complete task as incomplete.
    - **Action**: The `status` field is updated from 'complete' to 'incomplete'.

### Example Object

```json
{
  "id": 1,
  "title": "Implement feature X",
  "description": "Add the core logic for feature X as per the spec.",
  "status": "incomplete"
}
```
