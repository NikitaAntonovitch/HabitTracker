# Custom exception classes for the Habit Tracker application.
# All exceptions inherit from a base HabitTrackerError.

class HabitTrackerError(Exception):
    # Base class for all exceptions in this application.
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message

class HabitNotFoundError(HabitTrackerError):
    # Raised when a requested habit is not found in the tracker.
    def __init__(self, habit_id: str):
        super().__init__(f"Habit with ID '{habit_id}' was not found.")

class InvalidDateError(HabitTrackerError):
    # Raised when a provided date string does not match the required format.
    def __init__(self, date_str: str):
        super().__init__(f"Date '{date_str}' is invalid. Use YYYY-MM-DD format.")

class HabitAlreadyExistsError(HabitTrackerError):
    # Raised when trying to add a habit with a name that already exists.
    def __init__(self, name: str):
        super().__init__(f"A habit named '{name}' already exists.")
