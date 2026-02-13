import unittest
from habit import Habit
from analytics import calculate_longest_streak, longest_streak_across_all


class TestAnalytics(unittest.TestCase):

    def test_daily_streak(self):
        habit = Habit("Test Daily", "daily")
        habit.completion_events = [
            "2026-01-01",
            "2026-01-02",
            "2026-01-03"
        ]

        streak = calculate_longest_streak(habit)
        self.assertEqual(streak, 3)

    def test_weekly_streak(self):
        habit = Habit("Test Weekly", "weekly")
        habit.completion_events = [
            "2026-01-01",
            "2026-01-08",
            "2026-01-15"
        ]

        streak = calculate_longest_streak(habit)
        self.assertEqual(streak, 3)

    def test_longest_streak_across_all(self):
        habit1 = Habit("Daily Habit", "daily")
        habit1.completion_events = [
            "2026-01-01",
            "2026-01-02",
            "2026-01-03"
        ]

        habit2 = Habit("Weekly Habit", "weekly")
        habit2.completion_events = [
            "2026-01-01",
            "2026-01-08"
        ]

        habits = [habit1, habit2]

        overall = longest_streak_across_all(habits)
        self.assertEqual(overall, 3)


if __name__ == "__main__":
    unittest.main()
