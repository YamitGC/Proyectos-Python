import json # Standard Python module for reading and writing JSON
import os  # Standard module for interacting with the file system

# Path where the data file will be saved.
FILE_PATH = "database/students.json"

# Read the JSON file and return the list of saved clients.
def load_students():
    if not os.path.exists(FILE_PATH):
        return []
    
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
        
    except (json.JSONDecodeError, IOError):
        print("Warning: The data file could not be read. It will start with an empty list.")
        return []
    
# Write the complete list of clients in the JSON file.
def save_students(students):
    os.makedirs(os.path.dirname(FILE_PATH), exist_ok=True)

    try:
        with open(FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(students, f, ensure_ascii=False, indent=4)

    except IOError as e:
        print(f"Error saving data: {e}")