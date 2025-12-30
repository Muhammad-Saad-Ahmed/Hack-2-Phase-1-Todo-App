"""
Todo application CLI interface.
"""
from src.services.task_service import TaskService
from src.models.task import Priority
import src.cli.renderer as renderer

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
        renderer.render_header("Welcome to the Todo App!")
        print("Type 'help' for available commands.")
        
        while self.running:
            try:
                command = input("\nTodo App > ").strip()
                self.process_command(command)
            except (KeyboardInterrupt, EOFError):
                print("\nExiting...")
                break
    
    def process_command(self, command: str):
        """
        Process the user command.
        """
        if command.lower() in ["exit", "quit", "q"]:
            self.exit_app()
        elif command.lower() in ["help", "h", "?"]:
            self.show_help()
        elif command.lower().startswith("add"):
            self.handle_add_command(command)
        elif command.lower().startswith("list") or command.lower() == "l":
            self.handle_list_command(command)
        elif command.lower() in ["pending", "p"]:
            self.handle_pending_command()
        elif command.lower().startswith("complete"):
            self.handle_complete_command(command)
        elif command.lower().startswith("delete"):
            self.handle_delete_command(command)
        elif command.lower().startswith("update"):
            self.handle_update_command(command)
        else:
            renderer.render_error("Unknown command. Type 'help' for available commands.")
    
    def exit_app(self):
        self.running = False
        print("Goodbye!")
    
    def show_help(self):
        renderer.render_header("Help")
        print("  add - Add a new task (prompts for title, description, priority, etc.)")
        print("  list - List all tasks with optional filters and sorting")
        print("    --search <keyword> - Search tasks by keyword")
        print("    --status <status> - Filter by status (complete/incomplete)")
        print("    --priority <level> - Filter by priority (High/Medium/Low)")
        print("    --tags <tag1,tag2> - Filter by tags (must have all)")
        print("    --sort-by <key> - Sort by priority or title")
        print("  pending - List only pending tasks")
        print("  complete <task_id> - Mark a task as completed")
        print("  delete <task_id> - Delete a task")
        print("  update - Update a task (prompts for ID and all fields)")
        print("  help - Show this help message")
        print("  exit - Exit the application")
    
    def handle_add_command(self, command: str):
        from datetime import datetime
        renderer.render_header("Add New Task")
        title = input("Enter task title: ").strip()
        if not title:
            renderer.render_error("Title is required. Task not added.")
            return

        description = input("Enter task description (optional): ").strip()
        priority_str = input("Enter priority (High/Medium/Low, defaults to Medium): ").strip().upper()
        priority = Priority[priority_str] if priority_str in Priority.__members__ else Priority.MEDIUM
        tags_str = input("Enter tags (comma-separated, optional): ").strip()
        tags = [tag.strip() for tag in tags_str.split(',')] if tags_str else []
        due_date_str = input("Enter due date (YYYY-MM-DD, optional): ").strip()
        due_date = datetime.strptime(due_date_str, "%Y-%m-%d").date() if due_date_str else None
        recurrence_rule = input("Enter recurrence (daily/weekly, optional): ").strip()

        try:
            task = self.task_service.add_task(title, description, priority, tags, due_date, recurrence_rule)
            renderer.render_success(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            renderer.render_error(str(e))
    
    def handle_list_command(self, command: str):
        import shlex
        parts = shlex.split(command)
        
        search, status, priority, tags, sort_by = None, None, None, None, None
        i = 1
        while i < len(parts):
            if parts[i] == '--search':
                i += 1
                if i < len(parts): search = parts[i]
            elif parts[i] == '--status':
                i += 1
                if i < len(parts): status = parts[i]
            elif parts[i] == '--priority':
                i += 1
                if i < len(parts) and parts[i].upper() in Priority.__members__: priority = Priority[parts[i].upper()]
            elif parts[i] == '--tags':
                i += 1
                if i < len(parts): tags = [tag.strip() for tag in parts[i].split(',')]
            elif parts[i] == '--sort-by':
                i += 1
                if i < len(parts): sort_by = parts[i]
            i += 1

        tasks = self.task_service.get_filtered_tasks(search=search, status=status, priority=priority, tags=tags, sort_by=sort_by)
        renderer.render_header("Task List")
        renderer.render_task_list(tasks)

    def handle_pending_command(self):
        tasks = self.task_service.get_pending_tasks()
        renderer.render_header("Pending Tasks")
        renderer.render_task_list(tasks)

    def handle_complete_command(self, command: str):
        try:
            parts = command.split(" ", 1)
            if len(parts) < 2:
                renderer.render_error("Please provide a task ID. Usage: complete <task_id>")
                return

            task_id = int(parts[1])
            task = self.task_service.get_task_by_id(task_id)
            if task.completed:
                renderer.render_error(f"Task {task_id} is already complete.")
                return
            
            if self.task_service.complete_task(task_id):
                renderer.render_success(f"Task {task_id} marked as completed.")
            else:
                renderer.render_error(f"Task with ID {task_id} not found.")
        except ValueError:
            renderer.render_error("Please provide a valid task ID (number).")
        except KeyError:
            renderer.render_error(f"Task with ID {parts[1]} not found.")

    def handle_delete_command(self, command: str):
        try:
            parts = command.split(" ", 1)
            if len(parts) < 2:
                renderer.render_error("Please provide a task ID. Usage: delete <task_id>")
                return
            task_id = int(parts[1])
            if self.task_service.delete_task(task_id):
                renderer.render_success(f"Task {task_id} deleted successfully.")
            else:
                renderer.render_error(f"Task with ID {task_id} not found.")
        except ValueError:
            renderer.render_error("Please provide a valid task ID (number).")

    def handle_update_command(self, command: str):
        from datetime import datetime
        renderer.render_header("Update Task")
        try:
            task_id_input = input("Enter task ID to update: ").strip()
            if not task_id_input:
                renderer.render_error("Task ID is required. Update cancelled.")
                return
            task_id = int(task_id_input)
            
            existing_task = self.task_service.get_task_by_id(task_id)

            new_title = input(f"Enter new title (current: '{existing_task.title}', press Enter to keep): ").strip()
            new_description = input(f"Enter new description (current: '{existing_task.description}', press Enter to keep): ")
            priority_str = input(f"Enter new priority (current: {existing_task.priority.value}, High/Medium/Low, press Enter to keep): ").strip().upper()
            new_priority = Priority[priority_str] if priority_str in Priority.__members__ else None
            tags_str = input(f"Enter new tags (current: {', '.join(existing_task.tags)}, comma-separated, press Enter to keep): ")
            new_tags = [tag.strip() for tag in tags_str.split(',')] if tags_str else None
            due_date_str = input(f"Enter new due date (current: {existing_task.due_date}, YYYY-MM-DD, press Enter to keep): ").strip()
            new_due_date = datetime.strptime(due_date_str, "%Y-%m-%d").date() if due_date_str else None
            new_recurrence = input(f"Enter new recurrence (current: {existing_task.recurrence_rule}, daily/weekly, press Enter to keep): ").strip()

            self.task_service.update_task(
                task_id, 
                title=new_title or None, 
                description=new_description if new_description != "" else None, 
                priority=new_priority, 
                tags=new_tags,
                due_date=new_due_date,
                recurrence_rule=new_recurrence or None
            )
            renderer.render_success(f"Task {task_id} updated successfully.")
        except ValueError:
            renderer.render_error("Please provide a valid task ID (number).")
        except KeyError:
            renderer.render_error(f"Task with ID {task_id_input} not found.")