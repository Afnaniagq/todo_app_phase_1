"""Todo Manager class for handling business logic and CRUD operations."""
from typing import List, Optional
from src.models.todo import Todo
from src.models.exceptions import TaskNotFoundError, EmptyDescriptionError


class TodoManager:
    """
    Manages the collection of todos with CRUD operations.
    Uses in-memory storage with auto-incrementing IDs.
    """

    def __init__(self):
        self._tasks: List[Todo] = []
        self._next_id: int = 1

    def add_task(self, description: str) -> Todo:
        """
        Add a new task with the given description.

        Args:
            description: The task description

        Returns:
            The created Todo object with assigned ID

        Raises:
            EmptyDescriptionError: If description is empty or contains only whitespace
        """
        if not description or description.strip() == "":
            raise EmptyDescriptionError()

        task = Todo(
            id=self._next_id,
            description=description.strip()
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Todo]:
        """
        Get all tasks in the collection.

        Returns:
            List of all Todo objects
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Todo:
        """
        Get a specific task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Todo object with the specified ID

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise TaskNotFoundError(task_id)

    def update_task(self, task_id: int, new_description: str) -> Todo:
        """
        Update the description of an existing task.

        Args:
            task_id: The ID of the task to update
            new_description: The new description for the task

        Returns:
            The updated Todo object

        Raises:
            TaskNotFoundError: If no task with the given ID exists
            EmptyDescriptionError: If new description is empty or contains only whitespace
        """
        if not new_description or new_description.strip() == "":
            raise EmptyDescriptionError()

        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                updated_task = Todo(
                    id=task.id,
                    description=new_description.strip(),
                    completed=task.completed,
                    created_at=task.created_at
                )
                self._tasks[i] = updated_task
                return updated_task

        raise TaskNotFoundError(task_id)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if it didn't exist

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                self._tasks.pop(i)
                return True
        raise TaskNotFoundError(task_id)

    def mark_complete(self, task_id: int) -> Todo:
        """
        Mark a task as complete.

        Args:
            task_id: The ID of the task to mark complete

        Returns:
            The updated Todo object

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                updated_task = Todo(
                    id=task.id,
                    description=task.description,
                    completed=True,
                    created_at=task.created_at
                )
                self._tasks[i] = updated_task
                return updated_task
        raise TaskNotFoundError(task_id)

    def mark_incomplete(self, task_id: int) -> Todo:
        """
        Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark incomplete

        Returns:
            The updated Todo object

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                updated_task = Todo(
                    id=task.id,
                    description=task.description,
                    completed=False,
                    created_at=task.created_at
                )
                self._tasks[i] = updated_task
                return updated_task
        raise TaskNotFoundError(task_id)