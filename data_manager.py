import json
import os

DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "applicants.json")

def load_applicants():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

    # If file missing or empty, reset safely
    if not os.path.exists(DATA_FILE) or os.path.getsize(DATA_FILE) == 0:
        with open(DATA_FILE, "w") as file:
            json.dump([], file)

    with open(DATA_FILE, "r") as file:
        return json.load(file)

def save_applicants(applicants):
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

    with open(DATA_FILE, "w") as file:
        json.dump(applicants, file, indent=4)
