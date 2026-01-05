# Quickstart Guide: Console-Based Todo List Management System

**Feature**: 001-in-memory-todo
**Date**: 2026-01-04

## Prerequisites

- Python 3.13 or higher
- UV package manager

## Setup

1. Initialize the project:
   ```bash
   uv init
   ```

2. Install dependencies:
   ```bash
   uv add pytest
   ```

3. Create the project structure:
   ```bash
   mkdir -p src/{models,managers,cli}
   mkdir -p tests/{unit,integration}
   ```

## Project Structure

```
todo-app/
├── src/
│   ├── models/
│   │   └── todo.py          # Todo data model
│   ├── managers/
│   │   └── todo_manager.py  # Business logic
│   └── cli/
│       └── main.py          # CLI interface
├── tests/
│   ├── unit/
│   │   ├── test_models/
│   │   └── test_managers/
│   └── integration/
│       └── test_cli/
├── pyproject.toml
└── README.md
```

## Key Components

### 1. Todo Model (`src/models/todo.py`)
- Represents a single todo task
- Uses Python dataclass with type hints
- Includes ID, description, completion status, and creation timestamp

### 2. Todo Manager (`src/managers/todo_manager.py`)
- Handles all CRUD operations
- Maintains in-memory storage
- Provides validation and error handling

### 3. CLI Interface (`src/cli/main.py`)
- Loop-based console interface
- Uses emoji icons for enhanced UX
- Handles user input and displays results

## Running the Application

1. Execute the main CLI application:
   ```bash
   python -m src.cli.main
   ```

## Running Tests

1. Execute all unit tests:
   ```bash
   pytest tests/unit/
   ```

2. Execute all integration tests:
   ```bash
   pytest tests/integration/
   ```

## Key Features

- 📝 Add new tasks
- 🗑️ Delete tasks
- 🔄 Update task descriptions
- 📋 View all tasks
- ✅ Mark tasks as complete/incomplete
- Auto-increment ID generation
- Input validation
- Custom exception handling