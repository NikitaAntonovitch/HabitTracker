import sys
from pathlib import Path
from datetime import date
from logic import HabitTracker, sort_by_streak
from storage import FileManager
from exceptions import HabitTrackerError

def show_menu() -> None:
    # Print the options available in our application.
    print("\n--- Habit Tracker ---")
    print("1. Add Habit")
    print("2. Check-in Habit")
    print("3. List All Habits")
    print("4. View Due Today")
    print("5. View Statistics")
    print("6. Remove Habit")
    print("7. Exit")

def main():
    # The main entry point of our program. 
    # It contains the menu loop and handles user interactions.
    file_path = Path("data.json") # Path from pathlib makes file handling cleaner and more portable
    storage = FileManager(file_path)
    tracker = HabitTracker(storage)

    while True:
        show_menu()
        choice = input("Select an option (1-7): ").strip()

        try:
            if choice == "1":
                # Logic to add a new habit
                name = input("Habit name: ").strip()
                freq = input("Frequency (daily/weekly): ").strip()
                cat = input("Category: ").strip()
                tags_raw = input("Tags (comma-separated): ").strip()
                tags = {t.strip() for t in tags_raw.split(",")} if tags_raw else set()
                
                h = tracker.add_habit(name, freq, cat, tags)
                print(f"Success! Created habit: {h.name}")

            elif choice == "2":
                # Logic to check-in a habit
                habits = tracker.get_all()
                if not habits:
                    print("No habits found.")
                    continue
                
                for i, h in enumerate(habits, 1):
                    print(f"{i}. {h.name}")
                
                idx = int(input("Pick a habit number: ")) - 1
                if 0 <= idx < len(habits):
                    today_str = date.today().isoformat()
                    tracker.checkin(habits[idx].id, today_str)
                    print(f"Checked in: {habits[idx].name}")
                else:
                    print("Invalid number.")

            elif choice == "3":
                # List all habits
                habits = tracker.get_all()
                for h in habits:
                    print(f"- {h.name} [{h.category}] | Streak: {h.streak}")

            elif choice == "4":
                # Show habits due today using the generator
                print("DUE TODAY:")
                for h in tracker.due_today():
                    print(f"- {h.name}")

            elif choice == "5":
                # Show streaks using the lambda helper
                print("STATISTICS (Streaks):")
                sorted_list = sort_by_streak(tracker.get_all())
                for h in sorted_list:
                    print(f"- {h.name}: {h.streak} days")

            elif choice == "6":
                # Remove a habit
                habits = tracker.get_all()
                for i, h in enumerate(habits, 1):
                    print(f"{i}. {h.name}")
                idx = int(input("Select habit to delete: ")) - 1
                tracker.remove_habit(habits[idx].id)
                print("Habit removed.")

            elif choice == "7":
                print("Goodbye!")
                sys.exit(0)

            else:
                print("Invalid choice, try again.")

        except HabitTrackerError as e:
            # Catch our custom exceptions and show the message to the student
            print(f"Error: {e.message}")
        except ValueError as e:
            # Catch standard input errors
            print(f"Invalid input: {e}")
        except Exception as e:
            # Safety net for any other errors
            print(f"Something went wrong: {e}")

if __name__ == "__main__":
    main()
