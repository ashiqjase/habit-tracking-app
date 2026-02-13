import unittest
from habit import Habit


class TestHabit(unittest.TestCase):

    def test_create_daily_habit(self):
        habit = Habit("Exercise", "daily")
        self.assertEqual(habit.name, "Exercise")
        self.assertEqual(habit.periodicity, "daily")

    def test_create_weekly_habit(self):
        habit = Habit("Gym", "weekly")
        self.assertEqual(habit.name, "Gym")
        self.assertEqual(habit.periodicity, "weekly")

    def test_invalid_periodicity(self):
        with self.assertRaises(ValueError):
            Habit("Invalid Habit", "monthly")


if __name__ == "__main__":
    unittest.main()
