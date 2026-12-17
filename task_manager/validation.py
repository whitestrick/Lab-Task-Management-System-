from datetime import datetime


def validate_task_title(title):
    # len() checks that the title is not empty.
    # strip() removes spaces first, so "   " counts as empty.
    if len(title.strip()) > 0:
        return True
    return False


def validate_task_description(description):
    # Same idea: a description must contain at least one real character.
    if len(description.strip()) > 0:
        return True
    return False


def validate_due_date(due_date):
    # The date must look like YYYY-MM-DD, for example 2026-12-31.
    # strptime raises ValueError if the text does not match,
    # so we catch that error and return False instead of crashing.
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        return False
