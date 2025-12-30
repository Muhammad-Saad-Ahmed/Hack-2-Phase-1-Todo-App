# Quickstart: The New Look

This guide demonstrates the new professional styling of the Todo application.

## 1. Structured and Styled Output

Every command now provides a clear, structured output.

### Example: Adding a task
```bash
python main.py add "My first styled task"
```

**Output:**
```
[ SUCCESS ]
--------------------------------------------------
✔ Success: Task "My first styled task" added with ID 1.
```

## 2. The Styled Task List

The `list` command now displays a clean, aligned, and color-coded table.

### Example: Listing tasks
```bash
python main.py list
```

**Output:**
```
[ TASK LIST ]
--------------------------------------------------------------------------------
ID   | Status | Priority | Title                  | Tags
-----|--------|----------|------------------------|---------------------------
1    | [ ]    | (M)      | My first styled task   |
2    | [✔]    | (H)      | A completed high-prio... | work, critical
3    | [ ]    | (L)      | A low priority task    | personal
--------------------------------------------------------------------------------
```
*(Note: Colors are not shown here but will be applied in the terminal for priority and status)*

## 3. Styled Error Messages

Errors are now clearly distinguished.

### Example: Task not found
```bash
python main.py update 99
```

**Output:**
```
[ ERROR ]
--------------------------------------------------
✖ Error: Task with ID 99 not found.
```
