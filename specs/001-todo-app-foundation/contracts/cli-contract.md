# CLI Contract: Todo App Foundation & Task Creation

## Overview
This document specifies the command-line interface contract for the Todo application, defining the commands, inputs, outputs, and behavior.

## Commands

### 1. Add Task
**Command**: `add` or `a`
**Description**: Adds a new task to the todo list
**Input**: 
- Title (required): The title of the task
- Description (optional): Additional details about the task

**Usage**:
```
add "Task Title" "Optional description"
a "Task Title"
```

**Output**:
- Success: "Task added successfully with ID: {id}"
- Error: Appropriate error message

**Behavior**:
- Creates a new task with a unique ID
- Sets the completed flag to false by default
- Adds the task to the in-memory storage

### 2. List Tasks
**Command**: `list` or `l`
**Description**: Displays all tasks in the todo list
**Input**: None

**Usage**:
```
list
l
```

**Output**:
- If tasks exist: A formatted list showing ID, title, description, and completion status
- If no tasks: "No tasks in your list. Add a task to get started!"

**Behavior**:
- Retrieves all tasks from in-memory storage
- Displays them in a readable format

### 3. Help
**Command**: `help` or `h` or `?`
**Description**: Displays available commands and their usage
**Input**: None

**Usage**:
```
help
h
?
```

**Output**: List of available commands with descriptions

**Behavior**:
- Shows help information for all available commands

### 4. Exit
**Command**: `exit` or `quit` or `q`
**Description**: Exits the application
**Input**: None

**Usage**:
```
exit
quit
q
```

**Output**: None

**Behavior**:
- Terminates the application

## Data Format

### Task Representation
When displayed, tasks will be formatted as:
```
[ID] Title
     Description: Description text
     Status: Completed/Not Completed
```

### Example Output
```
[1] Buy groceries
     Description: Milk, eggs, bread
     Status: Not Completed

[2] Finish report
     Description: Complete the quarterly report
     Status: Not Completed
```

## Error Handling
- Invalid commands will display: "Unknown command. Type 'help' for available commands."
- Commands with insufficient arguments will display: "Insufficient arguments. Use 'help' for usage information."