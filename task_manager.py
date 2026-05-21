import json
from datetime import datetime
import os

TASKS_FILE = "tasks.json"

class TaskManager:
    def __init__(self, filepath=TASKS_FILE):
        self.filepath = filepath
        self.tasks = self._load_tasks()

    def _load_tasks(self):
        """Loads tasks from the JSON file safely."""
        if not os.path.exists(self.filepath):
            return []
        try:
            with open(self.filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, PermissionError) as e:
            print(f"Warning: Could not read {self.filepath} ({e}). Starting with empty list.")
            return []

    def _save_tasks(self):
        """Saves tasks to the JSON file."""
        try:
            with open(self.filepath, 'w', encoding='utf-8') as f:
                json.dump(self.tasks, f, indent=4)
        except PermissionError:
            print("Error: Permission denied when saving tasks.")

    def add_task(self, description):
        """Adds a new task."""
        description = description.strip()
        if not description:
            print("Error: Task description cannot be empty.")
            return

        # Generate a unique ID based on the highest existing ID
        next_id = max([task["id"] for task in self.tasks], default=0) + 1

        task = {
            "id": next_id,
            "description": description,
            "completed": False,
            "created_at": datetime.now().isoformat()
        }
        self.tasks.append(task)
        self._save_tasks()
        print(f"Task '{description}' added with ID {next_id}.")

    def view_tasks(self):
        """Displays all tasks."""
        if not self.tasks:
            print("No tasks found.")
            return

        print("\n--- Your Tasks ---")
        for task in self.tasks:
            status = "✓" if task["completed"] else " "
            # Format the ISO timestamp to a cleaner date format
            try:
                date_str = datetime.fromisoformat(task["created_at"]).strftime("%Y-%m-%d %H:%M")
            except ValueError:
                date_str = "Unknown date"

            print(f"{task['id']}. [{status}] {task['description']} (Created: {date_str})")
        print("------------------")

    def complete_task(self, task_id):
        """Marks a task as completed."""
        for task in self.tasks:
            if task["id"] == task_id:
                if task["completed"]:
                    print(f"Task {task_id} is already completed.")
                    return
                task["completed"] = True
                self._save_tasks()
                print(f"Task {task_id} marked as complete.")
                return
        print(f"Task {task_id} not found.")

    def delete_task(self, task_id):
        """Deletes a task."""
        initial_length = len(self.tasks)
        self.tasks = [task for task in self.tasks if task["id"] != task_id]
        
        if len(self.tasks) < initial_length:
            self._save_tasks()
            print(f"Task {task_id} deleted.")
        else:
            print(f"Task {task_id} not found.")


def main():
    manager = TaskManager()

    while True:
        try:
            print("\nDaily Task Manager")
            print("1. Add Task")
            print("2. View Tasks")
            print("3. Complete Task")
            print("4. Delete Task")
            print("5. Exit")

            choice = input("Enter your choice: ").strip()

            if choice == '1':
                description = input("Enter task description: ")
                manager.add_task(description)
            elif choice == '2':
                manager.view_tasks()
            elif choice == '3':
                try:
                    task_id = int(input("Enter the ID of the task to complete: "))
                    manager.complete_task(task_id)
                except ValueError:
                    print("Invalid input. Please enter a valid task ID number.")
            elif choice == '4':
                try:
                    task_id = int(input("Enter the ID of the task to delete: "))
                    manager.delete_task(task_id)
                except ValueError:
                    print("Invalid input. Please enter a valid task ID number.")
            elif choice == '5':
                print("Exiting Task Manager. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number from 1 to 5.")
        
        except KeyboardInterrupt:
            print("\nSession interrupted. Exiting Task Manager. Goodbye!")
            break

if __name__ == "__main__":
    main()