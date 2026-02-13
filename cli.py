from habit import Habit
from storage import load_habits, save_habits
from analytics import calculate_longest_streak, longest_streak_across_all


def run_cli():
    habits = load_habits()

    while True:
        print("\n1. Create Habit")
        print("2. Check-off Habit")
        print("3. Show Streaks")
        print("4. Longest Streak Overall")
        print("5. Exit")

        choice = input("Choose option: ")

        # Create Habit
        if choice == "1":
            name = input("Habit name: ")
            periodicity = input("Periodicity (daily/weekly): ")

            if periodicity not in ["daily", "weekly"]:
                print("Invalid periodicity! Please choose daily or weekly.")
            else:
                habit = Habit(name, periodicity)
                habits.append(habit)
                save_habits(habits)
                print("Habit created successfully.")

        # Check-off Habit
        elif choice == "2":
            if not habits:
                print("No habits available.")
                continue

            for i, h in enumerate(habits):
                print(i, h.name)

            try:
                index = int(input("Select habit number: "))

                if index < 0 or index >= len(habits):
                    print("Invalid habit number!")
                else:
                    habits[index].check_off()
                    save_habits(habits)
                    print("Habit checked successfully.")

            except ValueError:
                print("Please enter a valid number.")

        # Show streak for each habit
        elif choice == "3":
            if not habits:
                print("No habits available.")
                continue

            for h in habits:
                streak = calculate_longest_streak(h)
                print(f"{h.name} streak: {streak}")

        # Show longest streak across all habits
        elif choice == "4":
            overall = longest_streak_across_all(habits)
            print(f"Longest streak across all habits: {overall}")

        # Exit
        elif choice == "5":
            print("Exiting program.")
            break

        else:
            print("Invalid option. Please choose a number from 1 to 5.")

