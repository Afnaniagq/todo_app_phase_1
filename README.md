# Console-Based Todo List Management System

A simple, console-based todo list application built with Python. This application allows users to manage their tasks through a command-line interface with emoji-enhanced user experience.

## Features

- 📝 Add new todo tasks
- 📋 View all todo tasks
- ✅ Mark tasks as complete/incomplete
- 🔄 Update task descriptions
- 🗑️ Delete tasks
- 🚀 Intuitive emoji-enhanced interface

## Requirements

- Python 3.13 or higher
- UV package manager (optional, for dependency management)

## Setup

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -e .
   # Or for development:
   pip install -e ".[dev]"
   ```

## Usage

Run the application:
```bash
python -m src.cli.main
```

Follow the on-screen menu to interact with your todo list:

```
==================================================
📝 Console-Based Todo List Management System
==================================================
1. 📝 Add Task
2. 📋 View Tasks
3. ✅ Mark Complete
4. 🔄 Update Task
5. 🗑️ Delete Task
6. 🚀 Exit
==================================================
```

### Feature Demonstrations

1. **Add Task**: Select option 1, enter your task description, and it will be added with a unique ID
2. **View Tasks**: Select option 2 to see all your tasks with their completion status (✅ for complete, ⏳ for pending)
3. **Mark Complete**: Select option 3, enter the task ID to mark it as complete
4. **Update Task**: Select option 4, enter the task ID and new description
5. **Delete Task**: Select option 5, enter the task ID to remove it from your list
6. **Exit**: Select option 6 to quit the application

## Project Structure

```
src/
├── models/
│   ├── todo.py          # Data layer: Todo model with dataclass
│   └── exceptions.py    # Custom exception classes
├── managers/
│   └── todo_manager.py  # Business logic layer: CRUD operations
└── cli/
    └── main.py          # Presentation layer: CLI interface with emoji icons

tests/
├── unit/
│   ├── test_models/
│   └── test_managers/
└── integration/
    └── test_cli/
```

## Development

To run tests:
```bash
pytest
# Or for more verbose output:
pytest -v
```

## Testing

The application includes comprehensive unit and integration tests:
- Unit tests for data models and business logic
- Integration tests for CLI functionality
- All tests validate the acceptance criteria from the user stories

## Architecture

This project follows a three-tier architecture:
- **Presentation Layer** (`src/cli/`): Handles user interaction and console interface
- **Business Logic Layer** (`src/managers/`): Core CRUD operations and validation
- **Data Layer** (`src/models/`): Data structures using Python dataclasses