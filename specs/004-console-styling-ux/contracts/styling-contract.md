# Styling Contract: Professional Console UI

This document defines the visual language, including colors, symbols, and layout conventions, for the console application.

## 1. Color Palette

All colors are based on standard ANSI escape codes.

| Element         | Color  | ANSI Code      | Notes                                    |
|-----------------|--------|----------------|------------------------------------------|
| **Success**     | Green  | `\033[92m`     | For success messages (e.g., "Task added"). |
| **Error**       | Red    | `\033[91m`     | For error messages (e.g., "Task not found"). |
| **Warning**     | Yellow | `\033[93m`     | For warnings (e.g., overdue tasks).      |
| **Header**      | Cyan   | `\033[96m`     | For command output headers.              |
| **Priority High** | Red    | `\033[91m`     | For high-priority tasks.                 |
| **Priority Med**| Yellow | `\033[93m`     | For medium-priority tasks.               |
| **Priority Low**| Default| (none)         | For low-priority tasks.                  |
| **Completed**   | Green  | `\033[92m`     | For completed tasks' status symbol.      |
| **Reset**       | Reset  | `\033[0m`      | Resets all styling.                      |
| **Bold**        | Bold   | `\033[1m`      | For emphasis (e.g., in headers).         |

## 2. Symbol Legend

| Element    | Symbol | Notes                               |
|------------|--------|-------------------------------------|
| **Complete** | `✔`    | Indicates a completed task.         |
| **Pending**  | ` `    | (space) A pending task.             |
| **High Prio**| `H`    | High priority.                      |
| **Med Prio** | `M`    | Medium priority.                    |
| **Low Prio** | `L`    | Low priority.                       |
| **Due Date** | `⏰`    | Indicates a task has a due date.    |
| **Recurrence**| `🔁`   | Indicates a recurring task.         |

## 3. Layout and Formatting

### 3.1 Standard Command Output

All command outputs will follow this structure:

```
[ HEADER ]
--------------------------------------------------
[ Content of the output goes here... ]
```

### 3.2 Task List Table

The `list` command will display tasks in a formatted table:

**Header:**
```
ID   | Status | Priority | Title                                | Tags
-----|--------|----------|--------------------------------------|-----------------
```

**Row Example:**
```
1    | [✔]    | (H)      | A long task title that gets trunc... | tag1, tag2
2    | [ ]    | (L)      | Another task                         |
```

- **Column Widths**: Columns will have fixed widths to ensure alignment.
- **Truncation**: Long text in `Title` and `Tags` will be truncated with `...`.

### 3.3 Feedback Messages

- **Success**: `✔ Success: Task 1 added successfully.` (in Green)
- **Error**: `✖ Error: Task with ID 99 not found.` (in Red)
- **Info**: `> Info: No tasks to display.` (in default color)
