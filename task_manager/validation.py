"""Input validation functions for the task management system."""

from datetime import datetime


def validate_task_title(title):
    """Return True if valid; raise ValueError otherwise."""
    if not isinstance(title, str) or len(title.strip()) == 0:
        raise ValueError("Title cannot be empty.")
    if len(title.strip()) > 100:
        raise ValueError("Title must be 100 characters or fewer.")
    return True


def validate_task_description(description):
    """Return True if valid; raise ValueError otherwise."""
    if not isinstance(description, str) or len(description.strip()) == 0:
        raise ValueError("Description cannot be empty.")
    if len(description.strip()) > 500:
        raise ValueError("Description must be 500 characters or fewer.")
    return True


def validate_due_date(due_date):
    """Return True if a valid YYYY-MM-DD date; raise ValueError otherwise."""
    if not isinstance(due_date, str):
        raise ValueError("Due date must be text in YYYY-MM-DD format.")
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
    except ValueError:
        raise ValueError("Due date must be a valid date in YYYY-MM-DD format.")
    return True