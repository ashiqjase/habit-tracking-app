# Habit Tracking Application

## Project Overview

This project is a backend Habit Tracking Application developed in Python.

It allows users to:
- Create habits
- Track completion events
- Analyse streak performance

The system uses Object-Oriented Programming (OOP) for modelling habits and Functional Programming techniques for analytics.

The application supports both daily and weekly habits and provides:
- Longest streak per habit
- Longest streak across all habits

---

## Features

- Create daily and weekly habits
- Check-off habits
- Automatic streak calculation
- Longest streak per habit
- Longest streak across all habits
- JSON-based data persistence
- Command Line Interface (CLI)
- Automated unit testing using unittest

---

## Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- Functional Programming techniques
- JSON for data persistence
- unittest for automated testing

---

## Project Structure

```
Habit_Tracker_Project/
│
├── main.py
├── cli.py
├── habit.py
├── analytics.py
├── storage.py
├── habits.json
├── README.md
└── tests/
    ├── test_habit.py
    └── test_analytics.py
```

---

## How to Run the Application

1. Open Command Prompt.
2. Navigate to the project folder.
3. Run:

```
python main.py
```

The CLI menu will appear.

---

## How to Run Tests

Run the following command:

```
python -m unittest discover tests
```

If everything works correctly, you will see:

```
OK
```

---

## Predefined Habits

The application includes:
- 3 daily habits
- 2 weekly habits
- 4 weeks of example tracking data

These predefined habits are included to validate streak calculations and demonstrate daily vs weekly logic.

---

## Purpose of the Project

This project was developed as part of the course:

Object-Oriented and Functional Programming with Python

The goal was to design and implement a modular backend system using:
- Object-Oriented Programming principles
- Functional programming techniques
- Clean architecture design
- Automated unit testing

---

## Key Learning Outcomes

Through this project, the following skills were strengthened:
- Designing modular Python applications
- Implementing OOP concepts in real systems
- Applying functional programming to analytics
- Writing automated unit tests
- Managing persistent data using JSON



