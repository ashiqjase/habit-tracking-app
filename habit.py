from datetime import datetime


class Habit:
    """
    Represents a habit with a name, periodicity (daily/weekly),
    creation date, and completion history.
    """

    def __init__(self, name, periodicity):
        if periodicity not in ["daily", "weekly"]:
            raise ValueError("Periodicity must be 'daily' or 'weekly'.")

        self.name = name
        self.periodicity = periodicity
        self.created_date = datetime.now().strftime("%Y-%m-%d")
        self.completion_events = []

    def check_off(self):
        """
        Record today's date as a completion event.
        Prevent duplicate check-offs on the same day.
        """
        today = datetime.now().strftime("%Y-%m-%d")
        if today not in self.completion_events:
            self.completion_events.append(today)

    def to_dict(self):
        """
        Convert Habit object into dictionary for JSON storage.
        """
        return {
            "name": self.name,
            "periodicity": self.periodicity,
            "created_date": self.created_date,
            "events": self.completion_events,
        }

    @staticmethod
    def from_dict(data):
        """
        Create Habit object from dictionary (used when loading from JSON).
        """
        habit = Habit(data["name"], data["periodicity"])
        habit.created_date = data["created_date"]
        habit.completion_events = data["events"]
        return habit
