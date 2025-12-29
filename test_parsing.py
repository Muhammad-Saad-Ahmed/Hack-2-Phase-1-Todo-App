from src.cli.todo_app import TodoApp

# Create a test instance
app = TodoApp()

# Test the parsing function directly
title, description = app._parse_add_args_advanced('"Test Task with Spaces" "This is a description with multiple spaces and words"')
print(f'Parsed title: {title}')
print(f'Parsed description: {description}')

# Add a task using the parsing
task = app.task_service.add_task(title, description)
print(f'Task added with ID: {task.id}')
print(f'Task string representation:')
print(task)