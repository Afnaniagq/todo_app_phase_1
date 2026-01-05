"""Main CLI application for the Todo List Management System."""
from src.managers.todo_manager import TodoManager
from src.models.exceptions import EmptyDescriptionError, TaskNotFoundError
from typing import Optional


class TodoCLI:
    """Command Line Interface for the Todo application."""

    def __init__(self):
        self.manager = TodoManager()
        self.running = True

    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*50)
        print("📝 Console-Based Todo List Management System")
        print("="*50)
        print("1. 📝 Add Task")
        print("2. 📋 View Tasks")
        print("3. ✅ Mark Complete")
        print("4. 🔄 Update Task")
        print("5. 🗑️ Delete Task")
        print("6. 🚀 Exit")
        print("="*50)

    def get_user_choice(self) -> str:
        """Get user's menu choice."""
        try:
            choice = input("Select an option (1-6): ").strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            print("\n\nGoodbye! 👋")
            return "6"  # Return exit option

    def handle_add_task(self):
        """Handle adding a new task."""
        print("\n📝 Add New Task")
        description = input("Enter task description: ").strip()

        try:
            task = self.manager.add_task(description)
            print(f"✅ Task added successfully! ID: {task.id}")
        except EmptyDescriptionError as e:
            print(f"❌ Error: {e}")

    def handle_view_tasks(self):
        """Handle viewing all tasks."""
        print("\n📋 All Tasks:")
        tasks = self.manager.get_all_tasks()

        if not tasks:
            print("No tasks found. Your list is empty! 🎉")
            return

        for task in tasks:
            status_icon = "✅" if task.completed else "⏳"
            print(f"{status_icon} [{task.id}] {task.description}")

    def handle_mark_complete(self):
        """Handle marking a task as complete."""
        print("\n✅ Mark Task as Complete")
        task_id_str = input("Enter task ID to mark complete: ").strip()

        try:
            task_id = int(task_id_str)
            task = self.manager.mark_complete(task_id)
            print(f"✅ Task '{task.description}' marked as complete!")
        except ValueError:
            print("❌ Error: Please enter a valid task ID (number).")
        except TaskNotFoundError as e:
            print(f"❌ Error: {e}")
        except Exception:
            print("❌ Error: Please enter a valid task ID.")

    def handle_update_task(self):
        """Handle updating a task's description."""
        print("\n🔄 Update Task")
        task_id_str = input("Enter task ID to update: ").strip()

        try:
            task_id = int(task_id_str)
            task = self.manager.get_task_by_id(task_id)
            print(f"Current task: {task.description}")
            new_description = input("Enter new description: ").strip()

            updated_task = self.manager.update_task(task_id, new_description)
            print(f"✅ Task updated successfully! New description: {updated_task.description}")
        except ValueError:
            print("❌ Error: Please enter a valid task ID (number).")
        except TaskNotFoundError as e:
            print(f"❌ Error: {e}")
        except EmptyDescriptionError as e:
            print(f"❌ Error: {e}")
        except Exception:
            print("❌ Error: Please enter a valid task ID.")

    def handle_delete_task(self):
        """Handle deleting a task."""
        print("\n🗑️ Delete Task")
        task_id_str = input("Enter task ID to delete: ").strip()

        try:
            task_id = int(task_id_str)
            result = self.manager.delete_task(task_id)
            if result:
                print(f"✅ Task with ID {task_id} deleted successfully!")
        except ValueError:
            print("❌ Error: Please enter a valid task ID (number).")
        except TaskNotFoundError as e:
            print(f"❌ Error: {e}")
        except Exception:
            print("❌ Error: Please enter a valid task ID.")

    def handle_exit(self):
        """Handle exiting the application."""
        print("\n🚀 Thank you for using the Todo List Management System!")
        print("Goodbye! 👋")
        self.running = False

    def run(self):
        """Main application loop."""
        print("Welcome to the Todo List Management System! 🎉")
        while self.running:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == "1":
                self.handle_add_task()
            elif choice == "2":
                self.handle_view_tasks()
            elif choice == "3":
                self.handle_mark_complete()
            elif choice == "4":
                self.handle_update_task()
            elif choice == "5":
                self.handle_delete_task()
            elif choice == "6":
                self.handle_exit()
            else:
                print("❌ Invalid option. Please select a number between 1-6.")


def main():
    """Main function to run the CLI application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()