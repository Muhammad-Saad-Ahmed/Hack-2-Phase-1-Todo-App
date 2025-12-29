"""
In-memory storage for tasks using a list and dictionary for efficient operations.

This module provides the TaskStorage class which handles in-memory storage
of tasks using both a list for order and a dictionary for efficient ID lookups.
"""
from typing import Dict, List
from src.models.task import Task


class TaskStorage:
    """
    Handles in-memory storage of tasks using both a list for order and a dictionary for efficient ID lookups.
    """
    
    def __init__(self):
        """
        Initialize the storage with an empty list and dictionary.
        Also initialize the ID counter to 0.
        """
        self._tasks_list: List[Task] = []
        self._tasks_dict: Dict[int, Task] = {}
        self._next_id: int = 1
    
    def add_task(self, task: Task) -> None:
        """
        Add a task to the storage.
        
        Args:
            task (Task): The task to add
        """
        # Add to the list to maintain order
        self._tasks_list.append(task)
        
        # Add to the dictionary for efficient ID lookups
        self._tasks_dict[task.id] = task
        
        # Increment the next ID counter
        self._next_id = max(self._next_id, task.id + 1)
    
    def get_task_by_id(self, task_id: int) -> Task:
        """
        Get a task by its ID.
        
        Args:
            task_id (int): The ID of the task to retrieve
            
        Returns:
            Task: The task with the given ID
            
        Raises:
            KeyError: If no task with the given ID exists
        """
        if task_id not in self._tasks_dict:
            raise KeyError(f"No task with ID {task_id} exists")
        return self._tasks_dict[task_id]
    
    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the storage.
        
        Returns:
            List[Task]: A list of all tasks
        """
        return self._tasks_list.copy()  # Return a copy to prevent external modification
    
    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task.
        
        Returns:
            int: The next available ID
        """
        return self._next_id
    
    def has_tasks(self) -> bool:
        """
        Check if there are any tasks in storage.

        Returns:
            bool: True if there are tasks, False otherwise
        """
        return len(self._tasks_list) > 0

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was found and deleted, False otherwise
        """
        if task_id not in self._tasks_dict:
            return False

        task = self._tasks_dict[task_id]
        self._tasks_list.remove(task)
        del self._tasks_dict[task_id]

        return True