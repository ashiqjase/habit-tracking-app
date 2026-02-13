from datetime import datetime


def calculate_longest_streak(habit):
    dates = sorted(habit.completion_events)

    if not dates:
        return 0

    streak = 1
    max_streak = 1

    for i in range(1, len(dates)):
        prev = datetime.strptime(dates[i - 1], "%Y-%m-%d")
        curr = datetime.strptime(dates[i], "%Y-%m-%d")

        delta_days = (curr - prev).days

        # Daily habit → 1 day difference
        if habit.periodicity == "daily" and delta_days == 1:
            streak += 1

        # Weekly habit → 7 day difference
        elif habit.periodicity == "weekly" and delta_days == 7:
            streak += 1

        else:
            streak = 1

        max_streak = max(max_streak, streak)

    return max_streak
def longest_streak_across_all(habits):
    if not habits:
        return 0

    streaks = [calculate_longest_streak(h) for h in habits]
    return max(streaks)
