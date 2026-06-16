import json
from pathlib import Path

class FileManager:
    # Handles reading and writing habit data to a JSON file.
    # This class ensures our habits are saved even after we close the program.
    
    def __init__(self, filepath: Path):
        # Set up the file manager with the path to the data file.
        self.filepath = filepath

    def load(self) -> list[dict]:
        # Load the list of habit dictionaries from the file.
        # We use 'with' to make sure the file is closed properly even if there is an error.
        if not self.filepath.exists():
            return []
        
        with open(self.filepath, 'r', encoding='utf-8') as f:
            return json.load(f)

    def save(self, data: list[dict]) -> None:
        # Save the list of habit dictionaries to the file.
        # We use JSON formatting to make the file readable for humans.
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
