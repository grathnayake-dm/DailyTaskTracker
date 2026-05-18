
import json
from datetime import datetime

TASKS_FILE = "tasks.json"

def load_tasks():
    """Loads tasks from the JSON file."""
    try:
        with open(TASKS_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    """Saves tasks to the JSON file."""
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=4)

def add_task(description):
    """Adds a new task."""
    tasks = load_tasks()
    task = {
        "id": len(tasks) + 1,
        "description": description,
        "completed": False,
        "created_at": datetime.now().isoformat()
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task '{description}' added.")

def view_tasks():
    """Displays all tasks."""
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return

    print("\n--- Your Tasks ---")
    for task in tasks:
        status = "✓" if task["completed"] else " "
        print(f"{task['id']}. [{status}] {task['description']} (Created: {task['created_at'].split('T')[0]})")
    print("------------------")

def complete_task(task_id):
    """Marks a task as completed."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            print(f"Task {task_id} marked as complete.")
            return
    print(f"Task {task_id} not found.")

def delete_task(task_id):
    """Deletes a task."""
    tasks = load_tasks()
    initial_task_count = len(tasks)
    tasks = [task for task in tasks if task["id"] != task_id]
    if len(tasks) < initial_task_count:
        save_tasks(tasks)
        print(f"Task {task_id} deleted.")
    else:
        print(f"Task {task_id} not found.")

def main():
    """Main function for the task manager CLI."""
    while True:
        print("\nDaily Task Manager")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            description = input("Enter task description: ")
            add_task(description)
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            try:
                task_id = int(input("Enter the ID of the task to complete: "))
                complete_task(task_id)
            except ValueError:
                print("Invalid input. Please enter a number.")
        elif choice == '4':
            try:
                task_id = int(input("Enter the ID of the task to delete: "))
                delete_task(task_id)
            except ValueError:
                print("Invalid input. Please enter a number.")
        elif choice == '5':
            print("Exiting Task Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
