from src.cli.todo_app import TodoApp

# Create a test instance
app = TodoApp()

# Add a task with a long description
title = 'Test Task'
description = 'This is a very long description that should be completely visible when viewing the task list. It contains multiple sentences and lots of information that the user needs to see when reviewing their tasks.'

task = app.task_service.add_task(title, description)
print(f'Task added with ID: {task.id}')
print(f'Task title: {task.title}')
print(f'Task description: {task.description}')
print(f'Task string representation:')
print(task)