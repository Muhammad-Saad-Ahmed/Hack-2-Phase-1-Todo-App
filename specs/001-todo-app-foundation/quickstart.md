# Quickstart Guide: Todo App Foundation & Task Creation

## Getting Started

This guide will help you get up and running with the Todo application.

### Prerequisites
- Python 3.13 or higher
- Console/terminal access

### Running the Application

1. Navigate to the project directory
2. Execute the main application file:
   ```bash
   python src/cli/todo_app.py
   ```

### Basic Usage

Once the application is running, you'll see a prompt where you can enter commands:

#### Adding a Task
To add a task with both title and description:
```
add "My Task Title" "Task description goes here"
```

To add a task with only a title:
```
add "My Task Title"
```

#### Viewing All Tasks
To view all tasks in your list:
```
list
```

#### Getting Help
To see all available commands:
```
help
```

#### Exiting the Application
To exit the application:
```
exit
```

### Example Session

```
Todo App > add "Buy groceries" "Milk, eggs, bread"
Task added successfully with ID: 1

Todo App > add "Finish report"
Task added successfully with ID: 2

Todo App > list
[1] Buy groceries
     Description: Milk, eggs, bread
     Status: Not Completed

[2] Finish report
     Description: 
     Status: Not Completed

Todo App > help
Available commands:
  add <title> [description] - Add a new task
  list - List all tasks
  help - Show this help message
  exit - Exit the application

Todo App > exit
```

### Troubleshooting

- If you get a "command not found" error, ensure you're running Python from the correct directory
- If the application doesn't start, verify that Python 3.13+ is installed