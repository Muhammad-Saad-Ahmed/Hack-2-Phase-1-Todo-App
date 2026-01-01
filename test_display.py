from src.cli.todo_app import TodoApp

# Create a test instance
app = TodoApp()

# Add some test tasks
task1 = app.task_service.add_task('First Task', 'Description for first task')
task2 = app.task_service.add_task('Second Task', 'Description for second task')
task3 = app.task_service.add_task('Third Task', 'Description for third task')

# Mark one task as completed
app.task_service.complete_task(task2.id)

print('Testing task display with markers:')
print('All tasks:')
app.handle_list_command("list")

print('Pending tasks only:')
app.handle_pending_command()