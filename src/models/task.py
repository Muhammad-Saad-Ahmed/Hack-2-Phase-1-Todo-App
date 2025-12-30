"""
Task model representing a single todo item.

This module defines the Task class which represents a single todo item
with id, title, description, and completed flag.
"""
from typing import Optional, List
from enum import Enum
from datetime import date


class Priority(Enum):
    """
    Enum for task priority levels.
    """
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class Task:
    """
    Represents a single todo item with id, title, description, and completed flag.
    """
    
    def __init__(self, task_id: int, title: str, description: Optional[str] = None, completed: bool = False, priority: Priority = Priority.MEDIUM, tags: Optional[List[str]] = None, due_date: Optional[date] = None, recurrence_rule: Optional[str] = None):
        """
        Initialize a Task instance.
        
        Args:
            task_id (int): Unique identifier for the task
            title (str): Title of the task (required)
            description (str, optional): Description of the task (optional)
            completed (bool): Flag indicating if the task is completed (defaults to False)
            priority (Priority): Priority of the task (defaults to MEDIUM)
            tags (List[str], optional): A list of tags for the task
            due_date (date, optional): The due date of the task
            recurrence_rule (str, optional): The recurrence rule (e.g., 'daily', 'weekly')
        """
        if not title:
            raise ValueError("Title must be provided")
        
        self.id = task_id
        self.title = title
        self.description = description if description is not None else ""
        self.completed = completed
        self.priority = priority
        self.tags = tags if tags is not None else []
        self.due_date = due_date
        self.recurrence_rule = recurrence_rule

    def __str__(self):
        """
        String representation of the Task for debugging or simple display without styling.
        """
        status_marker = "[x]" if self.completed else "[ ]"
        priority_str = f"[{self.priority.value}]"
        tags_str = f"[{', '.join(self.tags)}]" if self.tags else ""
        due_date_str = f"Due: {self.due_date}" if self.due_date else ""
        recurrence_str = f"Rec: {self.recurrence_rule}" if self.recurrence_rule else ""
        return f"{status_marker} [{self.id}] {priority_str} {self.title} {tags_str} {due_date_str} {recurrence_str}\n     Description: {self.description}"

    def __repr__(self):
        """
        Developer-friendly representation of the Task.
        """
        return f"Task(id={self.id}, title='{self.title}', completed={self.completed}, priority={self.priority}, due_date={self.due_date}, recurrence='{self.recurrence_rule}')"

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

    def update(self, title: str = None, description: str = None, completed: bool = None, priority: Priority = None, tags: List[str] = None, due_date: date = None, recurrence_rule: str = None):
        """
        Update task properties.
        """
        if title is not None:
            if not title:
                raise ValueError("Title must be provided")
            self.title = title

        if description is not None:
            self.description = description

        if completed is not None:
            self.completed = completed
        
        if priority is not None:
            self.priority = priority
        
        if tags is not None:
            self.tags = tags
            
        if due_date is not None:
            self.due_date = due_date

        if recurrence_rule is not None:
            self.recurrence_rule = recurrence_rule