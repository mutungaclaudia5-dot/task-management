from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)


def add_task(tasks, title, description, due_date):
    """Validate the input, then add a new task (dict) to the tasks list."""
    if not (
        validate_task_title(title)
        and validate_task_description(description)
        and validate_due_date(due_date)
    ):
        return False

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date,
        "completed": False,
    }
    tasks.append(task)
    print(f"Task '{task['title']}' added successfully.")
    return True


def mark_task_as_complete(tasks, title):
    """Mark the first matching pending task as complete."""
    for task in tasks:
        if task["title"].lower() == title.strip().lower():
            if task["completed"]:
                print(f"Task '{task['title']}' is already complete.")
                return False
            task["completed"] = True
            print(f"Task '{task['title']}' marked as complete.")
            return True
    print(f"Error: No task found with the title '{title}'.")
    return False


def view_pending_tasks(tasks):
    """Print all tasks that are not completed and return them."""
    pending = [task for task in tasks if not task["completed"]]
    if not pending:
        print("No pending tasks.")
        return pending

    print("Pending tasks:")
    for i, task in enumerate(pending, start=1):
        print(f"{i}. {task['title']} - {task['description']} (Due: {task['due_date']})")
    return pending


def calculate_progress(tasks):
    """Return the percentage of completed tasks."""
    if not tasks:
        return 0.0
    completed = sum(1 for task in tasks if task["completed"])
    return (completed / len(tasks)) * 100