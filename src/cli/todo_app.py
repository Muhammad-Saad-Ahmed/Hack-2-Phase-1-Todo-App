"""
Todo application CLI interface.

This module provides the TodoApp class which implements the command-line
interface for the todo application, allowing users to add and view tasks.
"""
from src.services.task_service import TaskService
from src.models.task import Priority


class TodoApp:
    """
    Main CLI application class for the Todo app.
    """
    
    def __init__(self):
        """
        Initialize the Todo app with a task service.
        """
        self.task_service = TaskService()
        self.running = True
    
    def run(self):
        """
        Run the main application loop.
        """
        print("Welcome to the Todo App!")
        print("Type 'help' for available commands.")
        
        while self.running:
            try:
                command = input("\nTodo App > ").strip().lower()
                self.process_command(command)
            except KeyboardInterrupt:
                print("\nExiting...")
                break
            except EOFError:
                print("\nExiting...")
                break
    
    def process_command(self, command: str):
        """
        Process the user command.

        Args:
            command (str): The command entered by the user
        """
        if command in ["exit", "quit", "q"]:
            self.exit_app()
        elif command in ["help", "h", "?"]:
            self.show_help()
        elif command.startswith("add"):
            self.handle_add_command(command)
        elif command.startswith("list") or command == "l":
            self.handle_list_command(command)
        elif command in ["pending", "p"]:
            self.handle_pending_command()
        elif command.startswith("complete"):
            self.handle_complete_command(command)
        elif command.startswith("delete"):
            self.handle_delete_command(command)
        elif command.startswith("update"):
            self.handle_update_command(command)
        else:
            print("Unknown command. Type 'help' for available commands.")
    
    def exit_app(self):
        """
        Exit the application.
        """
        self.running = False
        print("Goodbye!")
    
    def show_help(self):
        """
        Show help information.
        """
        print("Available commands:")
        print("  add - Add a new task (prompts for title, description, priority, and tags)")
        print("  list - List all tasks with optional filters and sorting")
        print("    --search <keyword> - Search tasks by keyword")
        print("    --status <status> - Filter by status (complete/incomplete)")
        print("    --priority <level> - Filter by priority (High/Medium/Low)")
        print("    --tags <tag1,tag2> - Filter by tags (must have all)")
        print("    --sort-by <key> - Sort by priority or title")
        print("  pending - List only pending tasks")
        print("  complete <task_id> - Mark a task as completed")
        print("  delete <task_id> - Delete a task")
        print("  update - Update a task (prompts for ID, title, description, priority, and tags)")
        print("  help - Show this help message")
        print("  exit - Exit the application")
    
    def handle_add_command(self, command: str):
        """
        Handle the add command by prompting for title, description, priority, and tags.
        """
        print("Adding a new task...")

        title = input("Enter task title: ").strip()
        if not title:
            print("Title is required. Task not added.")
            return

        description = input("Enter task description (optional): ").strip()
        
        priority_str = input("Enter priority (High/Medium/Low, defaults to Medium): ").strip().upper()
        priority = Priority[priority_str] if priority_str in Priority.__members__ else Priority.MEDIUM

        tags_str = input("Enter tags (comma-separated, optional): ").strip()
        tags = [tag.strip() for tag in tags_str.split(',')] if tags_str else []

        try:
            task = self.task_service.add_task(title, description, priority, tags)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def handle_list_command(self, command: str):
        """
        Handle the list command to display all tasks separated by completion status,
        with optional filtering and sorting.
        """
        import shlex
        parts = shlex.split(command)
        
        search = None
        status = None
        priority = None
        tags = None
        sort_by = None

        i = 1
        while i < len(parts):
            if parts[i] == '--search':
                i += 1
                if i < len(parts):
                    search = parts[i]
            elif parts[i] == '--status':
                i += 1
                if i < len(parts):
                    status = parts[i]
            elif parts[i] == '--priority':
                i += 1
                if i < len(parts):
                    priority_str = parts[i].upper()
                    if priority_str in Priority.__members__:
                        priority = Priority[priority_str]
            elif parts[i] == '--tags':
                i += 1
                if i < len(parts):
                    tags = [tag.strip() for tag in parts[i].split(',')]
            elif parts[i] == '--sort-by':
                i += 1
                if i < len(parts):
                    sort_by = parts[i]
            i += 1

        all_tasks = self.task_service.get_filtered_tasks(search=search, status=status, priority=priority, tags=tags, sort_by=sort_by)

        if not all_tasks:
            print("No tasks to show.")
            return

        for task in all_tasks:
            print(task)

    def handle_pending_command(self):
        """
        Handle the pending command to display only pending tasks.
        """
        tasks = self.task_service.get_pending_tasks()

        if not tasks:
            print("No pending tasks.")
            return

        print("Pending tasks:")
        for task in tasks:
            print(task)

    def handle_complete_command(self, command: str):
        """
        Handle the complete command to mark a task as completed.

        Args:
            command (str): The complete command with task ID
        """
        try:
            parts = command.split(" ", 1)
            if len(parts) < 2:
                print("Please provide a task ID. Usage: complete <task_id>")
                return

            task_id = int(parts[1])
            task = self.task_service.get_task_by_id(task_id)
            if task.completed:
                print(f"Error: Task {task_id} is already complete.")
                return
            
            success = self.task_service.update_task(task_id, completed=True)

            if success:
                print(f"Task {task_id} marked as completed.")
            else:
                print(f"Task with ID {task_id} not found.")
        except ValueError:
            print("Please provide a valid task ID (number).")
        except KeyError:
            print(f"Task with ID {parts[1]} not found.")

    def handle_delete_command(self, command: str):
        """
        Handle the delete command to remove a task.

        Args:
            command (str): The delete command with task ID
        """
        try:
            parts = command.split(" ", 1)
            if len(parts) < 2:
                print("Please provide a task ID. Usage: delete <task_id>")
                return

            task_id = int(parts[1])
            success = self.task_service.delete_task(task_id)

            if success:
                print(f"Task {task_id} deleted successfully.")
            else:
                print(f"Task with ID {task_id} not found.")
        except ValueError:
            print("Please provide a valid task ID (number).")

    def handle_update_command(self, command: str):
        """
        Handle the update command to modify a task by prompting for inputs.
        """
        print("Updating a task...")

        try:
            task_id_input = input("Enter task ID to update: ").strip()
            if not task_id_input:
                print("Task ID is required. Update cancelled.")
                return

            task_id = int(task_id_input)
            
            try:
                existing_task = self.task_service.get_task_by_id(task_id)
            except KeyError:
                print(f"Task with ID {task_id} not found.")
                return

            new_title = input(f"Enter new title (current: '{existing_task.title}', press Enter to keep): ").strip()
            new_description = input(f"Enter new description (current: '{existing_task.description}', press Enter to keep): ")
            
            priority_str = input(f"Enter new priority (current: {existing_task.priority.value}, High/Medium/Low, press Enter to keep): ").strip().upper()
            new_priority = Priority[priority_str] if priority_str in Priority.__members__ else None

            tags_str = input(f"Enter new tags (current: {', '.join(existing_task.tags)}, comma-separated, press Enter to keep): ")
            new_tags = [tag.strip() for tag in tags_str.split(',')] if tags_str else None

            success = self.task_service.update_task(
                task_id, 
                title=new_title if new_title else None, 
                description=new_description if new_description != "" else None, 
                priority=new_priority, 
                tags=new_tags
            )

            if success:
                print(f"Task {task_id} updated successfully.")
            else:
                print(f"Failed to update task with ID {task_id}.")
        except ValueError:
            print("Please provide a valid task ID (number).")