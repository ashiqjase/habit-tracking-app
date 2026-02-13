import json
from habit import Habit

FILE_NAME = "habits.json"


def load_habits():
    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)
            return [Habit.from_dict(h) for h in data]
    except FileNotFoundError:
        return []


def save_habits(habits):
    with open(FILE_NAME, "w") as file:
        json.dump([h.to_dict() for h in habits], file, indent=4)
