from datetime import date
import uuid # UUID objects (universally unique identifiers) according to RFC 4122/9562
from models import Habit
from storage import FileManager
from exceptions import (
    HabitNotFoundError, 
    InvalidDateError, 
    HabitAlreadyExistsError
)
from utils import log_action, validate_habit_name, validate_date

class HabitTracker:
    # The brain of the application. It manages the collection of habits.
    
    def __init__(self, storage: FileManager): # constructor
        # Initialize the tracker and load existing data from storage.
        self.storage = storage
        self.habits: dict[str, Habit] = {} # Dict keyed by habit id
        self._load()

    def _load(self) -> None:
        # Helper method to load data into memory.
        data = self.storage.load()
        for item in data:
            h = Habit.from_dict(item)
            self.habits[h.id] = h

    def _save(self) -> None:
        # Helper method to save memory state back to the file.
        data = [h.to_dict() for h in self.habits.values()]
        self.storage.save(data)

    @log_action
    def add_habit(self, name: str, frequency: str, category: str, tags: set) -> Habit:
        # Create a new habit and save it.
        # It checks if the name is valid and if it's not a duplicate.
        if not validate_habit_name(name):
            raise ValueError("Name must be letters/digits and at least 2 chars.")
            
        if any(h.name.lower() == name.lower() for h in self.habits.values()):
            raise HabitAlreadyExistsError(name)

        new_h = Habit(
            id=str(uuid.uuid4()),
            name=name,
            frequency=frequency,
            category=category,
            created_at=date.today().isoformat(),
            checkins=[],
            tags=tags
        )
        self.habits[new_h.id] = new_h
        self._save()
        return new_h

    @log_action
    def remove_habit(self, habit_id: str) -> None:
        # Remove a habit from the tracker by its unique ID.
        if habit_id not in self.habits:
            raise HabitNotFoundError(habit_id)
        del self.habits[habit_id]
        self._save()

    @log_action
    def checkin(self, habit_id: str, date_str: str) -> None:
        # Mark a habit as completed for a specific date.
        if habit_id not in self.habits:
            raise HabitNotFoundError(habit_id)
        
        if not validate_date(date_str):
            raise InvalidDateError(date_str)

        habit = self.habits[habit_id]
        if date_str not in habit.checkins:
            habit.checkins.append(date_str)
            self._save()

    def get_all(self) -> list[Habit]:
        # Return a list of all current habits.
        return list(self.habits.values())

    def due_today(self):
        # A generator function that yields habits not yet done today.
        today = date.today().isoformat()
        for habit in self.habits.values():
            if today not in habit.checkins:
                yield habit

    def summary(self) -> dict:
        # Use dict comprehension to build a simple report of habit names and streaks.
        return {h.name: h.streak for h in self.habits.values()}

    def completed_today(self) -> list[Habit]:
        # Use list comprehension to get all habits finished today.
        today = date.today().isoformat()
        return [h for h in self.habits.values() if today in h.checkins]

# Use lambda to sort habits by streak.
# This sorts the list of habits from highest streak to lowest.
sort_by_streak = lambda habits: sorted(habits, key=lambda h: h.streak, reverse=True)


# Single underscore _method() = "private by convention" — it's just a hint to other developers: "don't use this outside the class"