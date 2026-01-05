# Data Model: Console-Based Todo List Management System

**Feature**: 001-in-memory-todo
**Date**: 2026-01-04
**Status**: Defined

## Todo Entity

### Fields
- **id**: `int` - Unique identifier for the task (auto-incremented)
- **description**: `str` - Text description of the task
- **completed**: `bool` - Status indicating if the task is completed (default: False)
- **created_at**: `datetime` - Timestamp when the task was created

### Relationships
- None (standalone entity)

### Validation Rules
- `id` must be a positive integer
- `description` must not be empty or contain only whitespace
- `completed` is a boolean value (True/False)
- `created_at` is automatically set when the task is created

### State Transitions
- `completed = False` → `completed = True` (when task is marked complete)
- `completed = True` → `completed = False` (when task completion is undone)

## TodoList Collection

### Fields
- **tasks**: `List[Todo]` - Collection of Todo entities
- **next_id**: `int` - Counter for generating unique IDs

### Relationships
- Contains multiple Todo entities

### Validation Rules
- All task IDs must be unique within the collection
- No duplicate tasks allowed
- Task IDs must be sequential (no gaps in auto-increment sequence)

### Operations
- Add a Todo to the collection
- Remove a Todo from the collection by ID
- Update a Todo in the collection
- Find a Todo by ID
- List all Todos in the collection
- Filter Todos by completion status