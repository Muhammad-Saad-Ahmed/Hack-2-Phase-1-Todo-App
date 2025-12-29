"""
Todo application CLI interface.

This module provides the TodoApp class which implements the command-line
interface for the todo application, allowing users to add and view tasks.
"""
from src.services.task_service import TaskService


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
        elif command in ["list", "l"]:
            self.handle_list_command()
        elif command in ["pending", "p"]:
            self.handle_pending_command()
        elif command.startswith("complete"):
            self.handle_complete_command(command)
        elif command.startswith("uncomplete"):
            self.handle_uncomplete_command(command)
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
        print("  add - Add a new task (prompts for title and description)")
        print("  list - List all tasks")
        print("  pending - List only pending tasks")
        print("  complete <task_id> - Mark a task as completed")
        print("  uncomplete <task_id> - Mark a task as incomplete")
        print("  delete <task_id> - Delete a task")
        print("  update <task_id> --title \"<new title>\" --description \"<new description>\" - Update a task")
        print("  help - Show this help message")
        print("  exit - Exit the application")
    
    def handle_add_command(self, command: str):
        """
        Handle the add command by prompting for title and description separately.

        Args:
            command (str): The add command
        """
        print("Adding a new task...")

        # Prompt for title
        title = input("Enter task title: ").strip()
        if not title:
            print("Title is required. Task not added.")
            return

        # Prompt for description (optional)
        description_input = input("Enter task description (optional, press Enter to skip): ")
        description = description_input if description_input.strip() else None

        try:
            task = self.task_service.add_task(title, description)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def _parse_add_args(self, args_str: str) -> tuple:
        """
        Parse the arguments for the add command.
        This is a simplified parser that handles quoted strings.

        Args:
            args_str (str): The arguments string

        Returns:
            tuple: (title, description) where description can be None
        """
        # Simple parsing for quoted strings
        parts = []
        current_part = ""
        in_quotes = False
        i = 0

        while i < len(args_str):
            char = args_str[i]

            if char == '"':
                in_quotes = not in_quotes
                # Don't add the quote character to the part
            elif char == ' ' and not in_quotes:
                if current_part:
                    parts.append(current_part)
                    current_part = ""
            else:
                current_part += char

            i += 1

        # Add the last part if it exists
        if current_part:
            parts.append(current_part)

        # Extract title and description
        title = parts[0] if len(parts) > 0 else ""
        description = parts[1] if len(parts) > 1 else None

        return title, description
    
    def handle_list_command(self):
        """
        Handle the list command to display all tasks separated by completion status.
        """
        all_tasks = self.task_service.get_all_tasks()

        if not all_tasks:
            print("No tasks to show.")
            return

        # Separate completed and pending tasks
        completed_tasks = [task for task in all_tasks if task.completed]
        pending_tasks = [task for task in all_tasks if not task.completed]

        # Display pending tasks first
        if pending_tasks:
            print("Pending tasks:")
            for task in pending_tasks:
                print(task)
            print()  # Add a blank line for separation

        # Display completed tasks
        if completed_tasks:
            print("Completed tasks:")
            for task in completed_tasks:
                print(task)
            print()  # Add a blank line for separation

        # If no tasks in either category
        if not pending_tasks and not completed_tasks:
            print("No tasks to show.")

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

    def handle_uncomplete_command(self, command: str):
        """
        Handle the uncomplete command to mark a task as incomplete.

        Args:
            command (str): The uncomplete command with task ID
        """
        try:
            parts = command.split(" ", 1)
            if len(parts) < 2:
                print("Please provide a task ID. Usage: uncomplete <task_id>")
                return

            task_id = int(parts[1])
            task = self.task_service.get_task_by_id(task_id)
            if not task.completed:
                print(f"Error: Task {task_id} is already incomplete.")
                return

            success = self.task_service.update_task(task_id, completed=False)

            if success:
                print(f"Task {task_id} marked as incomplete.")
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
        Handle the update command to modify a task by parsing arguments.

        Args:
            command (str): The update command
        """
        import shlex
        try:
            parts = shlex.split(command)
            if len(parts) < 2:
                print("Usage: update <task_id> [--title \"<new title>\"] [--description \"<new description>\"]")
                return

            task_id = int(parts[1])
            
            title = None
            description = None
            
            i = 2
            while i < len(parts):
                if parts[i] == '--title':
                    i += 1
                    if i < len(parts):
                        title = parts[i]
                elif parts[i] == '--description':
                    i += 1
                    if i < len(parts):
                        description = parts[i]
                i += 1
            
            if title is None and description is None:
                print("You must provide a new title or description.")
                return

            success = self.task_service.update_task(task_id, title=title, description=description)

            if success:
                print(f"Task {task_id} updated successfully.")
            else:
                print(f"Failed to update task with ID {task_id}.")
        except ValueError:
            print("Please provide a valid task ID (number).")
        except KeyError:
            print(f"Task with ID {parts[1]} not found.")