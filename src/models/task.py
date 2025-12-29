"""
Task model representing a single todo item.

This module defines the Task class which represents a single todo item
with id, title, description, and completed flag.
"""
from typing import Optional


class Task:
    """
    Represents a single todo item with id, title, description, and completed flag.
    """
    
    def __init__(self, task_id: int, title: str, description: Optional[str] = None, completed: bool = False):
        """
        Initialize a Task instance.
        
        Args:
            task_id (int): Unique identifier for the task
            title (str): Title of the task (required)
            description (str, optional): Description of the task (optional)
            completed (bool): Flag indicating if the task is completed (defaults to False)
        """
        if not title:
            raise ValueError("Title must be provided")
        
        self.id = task_id
        self.title = title
        self.description = description if description is not None else ""
        self.completed = completed

    def __str__(self):
        """
        String representation of the Task.
        """
        status_marker = "[x]" if self.completed else "[ ]"
        return f"{status_marker} [{self.id}] {self.title}\n     Description: {self.description}"

    def __repr__(self):
        """
        Developer-friendly representation of the Task.
        """
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"

    def mark_completed(self):
        """
        Mark the task as completed.
        """
        self.completed = True

    def mark_pending(self):
        """
        Mark the task as pending (not completed).
        """
        self.completed = False

    def update(self, title: str = None, description: str = None, completed: bool = None):
        """
        Update task properties.

        Args:
            title (str, optional): New title for the task
            description (str, optional): New description for the task
            completed (bool, optional): New completion status for the task
        """
        if title is not None:
            if not title:
                raise ValueError("Title must be provided")
            self.title = title

        if description is not None:
            self.description = description if description is not None else ""

        if completed is not None:
            self.completed = completed

    def __repr__(self):
        """
        Developer-friendly representation of the Task.
        """
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"