"""Custom exception classes for the todo application."""


class TaskNotFoundError(Exception):
    """Raised when a task is not found by ID."""
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found")


class EmptyDescriptionError(Exception):
    """Raised when a task description is empty or contains only whitespace."""
    def __init__(self):
        super().__init__("Task description cannot be empty or contain only whitespace")