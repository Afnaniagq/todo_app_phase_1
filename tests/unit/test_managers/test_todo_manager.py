"""Unit tests for the TodoManager class."""
import pytest
from src.managers.todo_manager import TodoManager
from src.models.todo import Todo
from src.models.exceptions import EmptyDescriptionError, TaskNotFoundError


class TestTodoManager:
    """Test cases for the TodoManager class."""

    def test_add_task_success(self):
        """Test adding a new task successfully."""
        manager = TodoManager()
        task = manager.add_task("Test task")

        assert task.id == 1
        assert task.description == "Test task"
        assert task.completed is False
        assert len(manager.get_all_tasks()) == 1

    def test_add_task_with_whitespace_description(self):
        """Test adding a task with whitespace-only description."""
        manager = TodoManager()

        with pytest.raises(EmptyDescriptionError):
            manager.add_task("   ")

        with pytest.raises(EmptyDescriptionError):
            manager.add_task("")

    def test_add_task_auto_increment_id(self):
        """Test that task IDs are auto-incremented."""
        manager = TodoManager()

        task1 = manager.add_task("First task")
        task2 = manager.add_task("Second task")
        task3 = manager.add_task("Third task")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_get_all_tasks_empty(self):
        """Test getting all tasks when the list is empty."""
        manager = TodoManager()
        tasks = manager.get_all_tasks()

        assert tasks == []
        assert len(tasks) == 0

    def test_get_all_tasks_with_items(self):
        """Test getting all tasks when there are items in the list."""
        manager = TodoManager()
        manager.add_task("Task 1")
        manager.add_task("Task 2")
        manager.add_task("Task 3")

        tasks = manager.get_all_tasks()

        assert len(tasks) == 3
        assert tasks[0].description == "Task 1"
        assert tasks[1].description == "Task 2"
        assert tasks[2].description == "Task 3"

    def test_get_task_by_id_success(self):
        """Test getting a task by its ID."""
        manager = TodoManager()
        added_task = manager.add_task("Test task")
        retrieved_task = manager.get_task_by_id(added_task.id)

        assert retrieved_task.id == added_task.id
        assert retrieved_task.description == added_task.description
        assert retrieved_task.completed == added_task.completed

    def test_get_task_by_id_not_found(self):
        """Test getting a task by an ID that doesn't exist."""
        manager = TodoManager()
        manager.add_task("Test task")

        with pytest.raises(TaskNotFoundError) as exc_info:
            manager.get_task_by_id(999)

        assert exc_info.value.task_id == 999

    def test_update_task_success(self):
        """Test updating a task's description successfully."""
        manager = TodoManager()
        original_task = manager.add_task("Original task")

        updated_task = manager.update_task(original_task.id, "Updated task")

        assert updated_task.id == original_task.id
        assert updated_task.description == "Updated task"
        assert updated_task.completed == original_task.completed

    def test_update_task_empty_description(self):
        """Test updating a task with an empty description."""
        manager = TodoManager()
        task = manager.add_task("Original task")

        with pytest.raises(EmptyDescriptionError):
            manager.update_task(task.id, "")

        with pytest.raises(EmptyDescriptionError):
            manager.update_task(task.id, "   ")

    def test_update_task_not_found(self):
        """Test updating a task that doesn't exist."""
        manager = TodoManager()
        manager.add_task("Test task")

        with pytest.raises(TaskNotFoundError) as exc_info:
            manager.update_task(999, "Updated description")

        assert exc_info.value.task_id == 999

    def test_delete_task_success(self):
        """Test deleting a task successfully."""
        manager = TodoManager()
        task = manager.add_task("Test task")

        result = manager.delete_task(task.id)

        assert result is True
        assert len(manager.get_all_tasks()) == 0

    def test_delete_task_not_found(self):
        """Test deleting a task that doesn't exist."""
        manager = TodoManager()
        manager.add_task("Test task")

        with pytest.raises(TaskNotFoundError) as exc_info:
            manager.delete_task(999)

        assert exc_info.value.task_id == 999

    def test_mark_complete_success(self):
        """Test marking a task as complete."""
        manager = TodoManager()
        task = manager.add_task("Test task")
        assert task.completed is False  # Initially incomplete

        completed_task = manager.mark_complete(task.id)

        assert completed_task.id == task.id
        assert completed_task.completed is True

    def test_mark_complete_not_found(self):
        """Test marking a task as complete when it doesn't exist."""
        manager = TodoManager()
        manager.add_task("Test task")

        with pytest.raises(TaskNotFoundError) as exc_info:
            manager.mark_complete(999)

        assert exc_info.value.task_id == 999

    def test_mark_incomplete_success(self):
        """Test marking a task as incomplete."""
        manager = TodoManager()
        task = manager.add_task("Test task")
        # First mark it complete
        completed_task = manager.mark_complete(task.id)
        assert completed_task.completed is True

        # Now mark it incomplete
        incomplete_task = manager.mark_incomplete(task.id)

        assert incomplete_task.id == task.id
        assert incomplete_task.completed is False

    def test_mark_incomplete_not_found(self):
        """Test marking a task as incomplete when it doesn't exist."""
        manager = TodoManager()
        manager.add_task("Test task")

        with pytest.raises(TaskNotFoundError) as exc_info:
            manager.mark_incomplete(999)

        assert exc_info.value.task_id == 999