"""Integration tests for the CLI application."""
import pytest
from unittest.mock import patch
from src.cli.main import TodoCLI
from src.models.todo import Todo


class TestTodoCLIIntegration:
    """Integration tests for the CLI application."""

    def test_add_task_integration(self):
        """Test adding a task through the CLI interface."""
        cli = TodoCLI()

        # Mock user input for adding a task
        with patch('builtins.input', side_effect=['1', 'Test task description', '6']):
            with patch('builtins.print') as mock_print:
                cli.run()

        # Verify that the task was added to the manager
        tasks = cli.manager.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].description == "Test task description"

    def test_view_tasks_integration(self):
        """Test viewing tasks through the CLI interface."""
        cli = TodoCLI()
        # Add a task first
        cli.manager.add_task("Test task for viewing")

        # Mock user input for viewing tasks
        with patch('builtins.input', side_effect=['2', '6']):
            cli.run()

        # Verify that the task is still there
        tasks = cli.manager.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].description == "Test task for viewing"

    def test_mark_complete_integration(self):
        """Test marking a task as complete through the CLI interface."""
        cli = TodoCLI()
        # Add a task first
        task = cli.manager.add_task("Test task for completion")

        # Mock user input for marking complete
        with patch('builtins.input', side_effect=['3', str(task.id), '6']):
            cli.run()

        # Verify that the task is marked as complete
        retrieved_task = cli.manager.get_task_by_id(task.id)
        assert retrieved_task.completed is True

    def test_update_task_integration(self):
        """Test updating a task through the CLI interface."""
        cli = TodoCLI()
        # Add a task first
        task = cli.manager.add_task("Original task")

        # Mock user input for updating task
        with patch('builtins.input', side_effect=['4', str(task.id), 'Updated task', '6']):
            cli.run()

        # Verify that the task was updated
        updated_task = cli.manager.get_task_by_id(task.id)
        assert updated_task.description == "Updated task"

    def test_delete_task_integration(self):
        """Test deleting a task through the CLI interface."""
        cli = TodoCLI()
        # Add a task first
        task = cli.manager.add_task("Test task for deletion")

        # Mock user input for deleting task
        with patch('builtins.input', side_effect=['5', str(task.id), '6']):
            cli.run()

        # Verify that the task was deleted
        tasks = cli.manager.get_all_tasks()
        assert len(tasks) == 0

    def test_add_multiple_tasks_integration(self):
        """Test adding multiple tasks through the CLI interface."""
        cli = TodoCLI()

        # Mock user input for adding multiple tasks
        user_inputs = [
            '1', 'First task',      # Add first task
            '1', 'Second task',     # Add second task
            '2',                    # View tasks
            '6'                     # Exit
        ]

        with patch('builtins.input', side_effect=user_inputs):
            cli.run()

        # Verify that both tasks were added
        tasks = cli.manager.get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0].description == "First task"
        assert tasks[1].description == "Second task"

    def test_view_tasks_integration(self):
        """Test viewing tasks through the CLI interface."""
        cli = TodoCLI()
        # Add tasks first
        cli.manager.add_task("First task")
        cli.manager.add_task("Second task")

        # Mock user input for viewing tasks
        with patch('builtins.input', side_effect=['2', '6']):
            with patch('builtins.print') as mock_print:
                cli.run()

        # Verify that the print function was called with the tasks
        # Check that print was called with the task information
        print_calls = [str(call) for call in mock_print.call_args_list if call[0] and 'First task' in str(call[0])]
        assert any('First task' in call for call in print_calls) or len([call for call in mock_print.call_args_list if call[0] and 'First task' in str(call[0])]) > 0