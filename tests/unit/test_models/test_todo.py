"""Unit tests for the Todo model."""
import pytest
from datetime import datetime
from src.models.todo import Todo


class TestTodo:
    """Test cases for the Todo dataclass."""

    def test_todo_creation_with_defaults(self):
        """Test creating a Todo with default values."""
        todo = Todo(id=1, description="Test task")

        assert todo.id == 1
        assert todo.description == "Test task"
        assert todo.completed is False
        assert isinstance(todo.created_at, datetime)

    def test_todo_creation_with_all_fields(self):
        """Test creating a Todo with all fields specified."""
        fixed_date = datetime(2026, 1, 4, 10, 0, 0)
        todo = Todo(id=1, description="Test task", completed=True, created_at=fixed_date)

        assert todo.id == 1
        assert todo.description == "Test task"
        assert todo.completed is True
        assert todo.created_at == fixed_date

    def test_todo_str_representation(self):
        """Test the string representation of a Todo."""
        todo = Todo(id=1, description="Test task")
        # Since Todo uses dataclass, it automatically gets a __repr__ method
        assert "id=1" in repr(todo)
        assert "description='Test task'" in repr(todo)

    def test_todo_equality(self):
        """Test equality comparison between Todo objects."""
        # Create todos with the same explicit created_at time to ensure equality
        from datetime import datetime
        fixed_time = datetime(2026, 1, 4, 10, 0, 0)

        todo1 = Todo(id=1, description="Test task", created_at=fixed_time)
        todo2 = Todo(id=1, description="Test task", created_at=fixed_time)
        todo3 = Todo(id=2, description="Test task", created_at=fixed_time)

        assert todo1 == todo2  # Same id, description, and created_at
        assert todo1 != todo3  # Different id

    def test_todo_with_empty_description(self):
        """Test creating a Todo with an empty description."""
        todo = Todo(id=1, description="")
        assert todo.description == ""

    def test_todo_post_init_sets_current_time(self):
        """Test that created_at is set to current time when not provided."""
        before_creation = datetime.now()
        todo = Todo(id=1, description="Test task")
        after_creation = datetime.now()

        assert before_creation <= todo.created_at <= after_creation