from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Todo:
    """
    Represents a single todo task with unique identifier, description,
    completion status, and creation timestamp.
    """
    id: int
    description: str
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        """Initialize created_at with current time if not provided."""
        if self.created_at is None:
            self.created_at = datetime.now()