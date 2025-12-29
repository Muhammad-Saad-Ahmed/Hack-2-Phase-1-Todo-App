"""
Task service to manage task operations.

This module provides the TaskService class which handles task operations
like adding, retrieving, and checking for tasks.
"""
from typing import List, Optional
from src.models.task import Task
from src.services.task_storage import TaskStorage


class TaskService:
    """
    Service class to handle task operations like adding, retrieving, and updating tasks.
    """
    
    def __init__(self):
        """
        Initialize the task service with a storage instance.
        """
        self.storage = TaskStorage()
    
    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task with a unique ID.
        
        Args:
            title (str): The title of the task (required)
            description (str, optional): The description of the task (optional)
            
        Returns:
            Task: The newly created task with a unique ID
        """
        if not title:
            raise ValueError("Title must be provided")
        
        # Generate a unique ID for the new task
        task_id = self.storage.get_next_id()
        
        # Create a new Task instance
        task = Task(task_id=task_id, title=title, description=description, completed=False)
        
        # Add the task to storage
        self.storage.add_task(task)
        
        return task
    
    def get_task_by_id(self, task_id: int) -> Task:
        """
        Get a task by its ID.
        
        Args:
            task_id (int): The ID of the task to retrieve
            
        Returns:
            Task: The task with the given ID
        """
        return self.storage.get_task_by_id(task_id)
    
    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.
        
        Returns:
            List[Task]: A list of all tasks
        """
        return self.storage.get_all_tasks()
    
    def has_tasks(self) -> bool:
        """
        Check if there are any tasks.

        Returns:
            bool: True if there are tasks, False otherwise
        """
        return self.storage.has_tasks()

    def complete_task(self, task_id: int) -> bool:
        """
        Mark a task as completed.

        Args:
            task_id (int): The ID of the task to mark as completed

        Returns:
            bool: True if the task was found and updated, False otherwise
        """
        try:
            task = self.storage.get_task_by_id(task_id)
            task.mark_completed()
            return True
        except KeyError:
            return False

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was found and deleted, False otherwise
        """
        return self.storage.delete_task(task_id)

    def get_pending_tasks(self) -> list:
        """
        Get all pending (not completed) tasks.

        Returns:
            list: A list of pending tasks
        """
        all_tasks = self.storage.get_all_tasks()
        return [task for task in all_tasks if not task.completed]

    def update_task(self, task_id: int, title: str = None, description: str = None, completed: bool = None) -> bool:
        """
        Update a task's properties.

        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task
            completed (bool, optional): New completion status for the task

        Returns:
            bool: True if the task was found and updated, False otherwise
        """
        try:
            task = self.storage.get_task_by_id(task_id)
            task.update(title, description, completed)
            return True
        except KeyError:
            return False