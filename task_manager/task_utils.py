"""Task-related functions. Tasks are stored as a list of dictionaries:

    {"title": str, "description": str, "due_date": "YYYY-MM-DD", "completed": bool}
"""

from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)


def add_task(tasks, title, description, due_date):
    """Validate input (raises ValueError if invalid) and add a new task. Returns the task."""
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    }
    tasks.append(task)
    return task


def mark_task_as_complete(tasks, title):
    """Mark the first matching task as complete. Returns True if found."""
    for task in tasks:
        if task["title"].lower() == title.strip().lower():
            task["completed"] = True
            return True
    print(f"Error: No task found with title '{title}'.")
    return False


def view_pending_tasks(tasks):
    """Print and return all tasks that are not yet completed."""
    pending = [task for task in tasks if not task["completed"]]
    if not pending:
        print("No pending tasks.")
    else:
        print("Pending tasks:")
        for i, task in enumerate(pending, start=1):
            print(f"{i}. {task['title']} - {task['description']} (due {task['due_date']})")
    return pending


def calculate_progress(tasks):
    """Return the percentage (0-100) of tasks that are completed."""
    if not tasks:
        return 0.0
    done = sum(1 for task in tasks if task["completed"])
    return done / len(tasks) * 100