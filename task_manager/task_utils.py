from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# Define tasks list
# Each task is a dictionary, for example:
# {"title": "Buy milk", "description": "2 litres", "due_date": "2026-12-31", "completed": False}
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
    # Check all three inputs first. If any is invalid, stop and explain.
    if not validate_task_title(title):
        print("Invalid title. It cannot be empty.")
        return
    if not validate_task_description(description):
        print("Invalid description. It cannot be empty.")
        return
    if not validate_due_date(due_date):
        print("Invalid due date. Use the format YYYY-MM-DD.")
        return

    # Build one task as a dictionary and add it to the list
    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date,
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")


# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    # index is the position in the list (0 is the first task)
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
    else:
        print("Invalid task number.")


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    found_pending = False
    for index, task in enumerate(tasks):
        if not task["completed"]:
            # Show index + 1 so users see 1, 2, 3 instead of 0, 1, 2
            print(f"{index + 1}. {task['title']} - {task['description']} (Due: {task['due_date']})")
            found_pending = True
    if not found_pending:
        print("No pending tasks.")


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    # Avoid dividing by zero when there are no tasks
    if len(tasks) == 0:
        progress = 0
    else:
        completed = 0
        for task in tasks:
            if task["completed"]:
                completed += 1
        progress = completed / len(tasks) * 100
    return progress
