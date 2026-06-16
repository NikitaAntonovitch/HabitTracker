# Habit Tracker CLI

A command-line application to track and analyze daily habits. Built with Python as a university final project.

## Features
- **Habit Management:** Add and remove habits with categories and tags.
- **Activity Tracking:** Mark habits as completed for the day.
- **Streak Calculation:** Automatically tracks current consecutive completion streaks.
- **Statistics:** View habits due today and a summary of all streaks.
- **Persistence:** All data is saved to `data.json` using context managers.

## Technical Requirements Met
- **Classes:** `Habit`, `HabitTracker`, `FileManager`.
- **Custom Decorator:** `@log_action` for method logging.
- **Lambda:** Helper for sorting habits by streak.
- **Collections:** Usage of `list` (check-ins), `dict` (habit database), and `set` (tags).
- **Comprehensions:** List and Dict comprehensions for stats.
- **Generator:** Yielding habits due today.
- **File I/O:** Safe handling with `with` and JSON serialization.
- **Regex:** Input validation for names and dates.
- **Custom Exceptions:** Specific error handling for habit operations.

## Installation & Running

### Prerequisites
- Python 3.10 or higher.

### How to Run
1. Navigate to the project directory.
2. Run the application:
   ```bash
   python main.py
   ```

## Usage Guide
1. **Add Habit:** Create a new habit (e.g., "Exercise", "Daily").
2. **Check-in:** Select a habit to mark it as completed for today.
3. **List Habits:** View all habits and their current status.
4. **View Due Today:** See what's left on your list.
5. **View Statistics:** See your streaks sorted by performance.
