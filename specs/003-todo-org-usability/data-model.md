# Data Model: Task Enhancements

This document defines the updated data structure for the `Task` entity, incorporating new attributes for organization and usability.

## Entity: Task

Represents a single to-do item with extended attributes for prioritization and categorization.

### Attributes

| Attribute     | Type                | Description                                  | Constraints                                                | Default          |
|---------------|---------------------|----------------------------------------------|------------------------------------------------------------|------------------|
| `id`          | Integer             | A unique identifier for the task.            | Required, Unique, System-generated                         | N/A              |
| `title`       | String              | A brief summary of the task.                 | Required, Non-empty                                        | N/A              |
| `description` | String              | A more detailed description of the task.     | Optional                                                   | `""` (Empty String) |
| `status`      | String              | The current completion status of the task.   | Required, Enum ('incomplete', 'complete')                  | `'incomplete'`     |
| `priority`    | Enum (`Priority`)   | The priority level of the task.              | Required, Enum (`HIGH`, `MEDIUM`, `LOW`)                     | `Priority.MEDIUM`  |
| `tags`        | List of Strings     | A list of tags or categories for the task.   | Optional                                                   | `[]` (Empty List)  |

### Enumerations

#### `Priority`

An enumeration to represent the fixed set of priority levels.

| Member  | Value    |
|---------|----------|
| `HIGH`  | 'High'   |
| `MEDIUM`| 'Medium' |
| `LOW`   | 'Low'    |

### Example Object

```json
{
  "id": 1,
  "title": "Design the new API",
  "description": "Create the OpenAPI spec for the v2 API.",
  "status": "incomplete",
  "priority": "High",
  "tags": ["work", "api", "backend"]
}
```
