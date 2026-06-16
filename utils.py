import re
import functools
from datetime import datetime

def log_action(func):
    # A custom decorator that prints a message whenever a method is called.
    # It shows the name of the function and the exact time it was used.
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        now = datetime.now().strftime("%H:%M:%S")
        print(f"[LOG] {func.__name__} called at {now}")
        return func(*args, **kwargs)
    return wrapper

def validate_habit_name(name: str) -> bool:
    # Use Regular Expressions to check if the habit name is valid.
    # We only allow letters, numbers, and spaces. It must be at least 2 characters.
    pattern = r"^[A-Za-z0-9 ]{2,}$"
    return bool(re.match(pattern, name))

def validate_date(date_str: str) -> bool:
    # Use Regular Expressions to check if the date format is YYYY-MM-DD.
    pattern = r"^\d{4}-\d{2}-\d{2}$"
    return bool(re.match(pattern, date_str))
