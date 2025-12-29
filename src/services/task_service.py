"""
Task service to manage task operations.

This module provides the TaskService class which handles task operations
like adding, retrieving, and checking for tasks.
"""
from typing import List, Optional
from src.models.task import Task, Priority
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
    
    def add_task(self, title: str, description: Optional[str] = None, priority: Priority = Priority.MEDIUM, tags: Optional[List[str]] = None) -> Task:
        """
        Add a new task with a unique ID.
        
        Args:
            title (str): The title of the task (required)
            description (str, optional): The description of the task (optional)
            priority (Priority): The priority of the task
            tags (List[str], optional): The tags for the task
            
        Returns:
            Task: The newly created task with a unique ID
        """
        if not title:
            raise ValueError("Title must be provided")
        
        # Generate a unique ID for the new task
        task_id = self.storage.get_next_id()
        
        # Create a new Task instance
        task = Task(task_id=task_id, title=title, description=description, completed=False, priority=priority, tags=tags)
        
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

    def get_filtered_tasks(self, search: str = None, status: str = None, priority: Priority = None, tags: List[str] = None, sort_by: str = None) -> List[Task]:
        """
        Get a list of tasks based on filters and sorting.
        """
        tasks = self.get_all_tasks()

        if search:
            tasks = [task for task in tasks if search.lower() in task.title.lower() or search.lower() in task.description.lower()]
        
        if status:
            if status == "complete":
                tasks = [task for task in tasks if task.completed]
            elif status == "incomplete":
                tasks = [task for task in tasks if not task.completed]

        if priority:
            tasks = [task for task in tasks if task.priority == priority]
            
        if tags:
            tasks = [task for task in tasks if all(tag in task.tags for tag in tags)]

        if sort_by:
            if sort_by == "priority":
                priority_map = {Priority.HIGH: 0, Priority.MEDIUM: 1, Priority.LOW: 2}
                tasks.sort(key=lambda x: priority_map.get(x.priority, 99))
            elif sort_by == "title":
                tasks.sort(key=lambda x: x.title.lower())

        return tasks

    def update_task(self, task_id: int, title: str = None, description: str = None, completed: bool = None, priority: Priority = None, tags: List[str] = None) -> bool:
        """
        Update a task's properties.

        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task
            completed (bool, optional): New completion status for the task
            priority (Priority, optional): New priority for the task
            tags (List[str], optional): New list of tags for the task

        Returns:
            bool: True if the task was found and updated, False otherwise
        """
        try:
            task = self.storage.get_task_by_id(task_id)
            task.update(title=title, description=description, completed=completed, priority=priority, tags=tags)
            return True
        except KeyError:
            return False