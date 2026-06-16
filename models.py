from dataclasses import dataclass  # Automatically generates __init__, __repr__, __eq__ etc. for a class
from datetime import date, timedelta  # Just classes/types imported for use as type hints or values

@dataclass
class Habit:
    # Data model representing a single habit.
    # Includes fields for identification, tracking, and metadata.
    id: str           # uuid string
    name: str         # Name of the habit
    frequency: str    # "daily" or "weekly"
    category: str     # Category like "Health" or "Work"
    created_at: str   # ISO date string
    checkins: list    # List of date strings
    tags: set         # Set of string tags

    @property # lets you access a method like an attribute — no parentheses() needed
    def streak(self) -> int:
        # Calculate current consecutive completion streak.
        # This logic checks how many days in a row the habit was done.
        if not self.checkins:
            return 0
        
        # Sort checkins from newest to oldest
        sorted_dates = sorted([date.fromisoformat(d) for d in self.checkins], reverse=True)
        today = date.today()
        
        # If no check-in today or yesterday, the streak is zero
        if sorted_dates[0] < today - timedelta(days=1):
            return 0
            
        count = 0
        current = sorted_dates[0]
        for d in sorted_dates:
            if d == current:
                count += 1
                current -= timedelta(days=1)
            elif d > current:
                continue
            else:
                break
        return count

    def to_dict(self) -> dict:
        # Convert habit object to a dictionary for JSON saving.
        # We must change the set of tags to a list because JSON cannot save sets.
        return {
            "id": self.id,
            "name": self.name,
            "frequency": self.frequency,
            "category": self.category,
            "created_at": self.created_at,
            "checkins": self.checkins,
            "tags": list(self.tags)
        }

    @classmethod  # Loads a habit from my data.json file
    def from_dict(cls, data: dict) -> "Habit":
        # Create a habit object from a dictionary loaded from JSON.
        # We convert the list of tags back into a set for faster lookups.
        return cls(
            id=data["id"],
            name=data["name"],
            frequency=data["frequency"],
            category=data["category"],
            created_at=data["created_at"],
            checkins=data["checkins"],
            tags=set(data.get("tags", []))
        )
