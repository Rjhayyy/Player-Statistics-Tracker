# Player Statistics Tracker

A simple command-line application built with Python that allows users to register players, manage their records, and view player statistics.

## Features

- Register multiple players
- Store player information:
  - Name
  - Age
  - Game
  - Wins
  - Losses
- Update existing player records
- View individual player statistics
- Display all registered players
- Input validation to prevent invalid entries
- Menu-driven interface

## Technologies Used

- Python

## Project Structure

```text
Player Statistics Tracker/
├── main.py
└── registration.py
```

## How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/Rjhayyy/Player-Statistics-Tracker
   ```
2. Navigate to the project folder:
   ```bash
   cd "Player Statistics Tracker"
   ```
3. Run the application:
   ```bash
   python main.py
   ```

## Current Limitations

- Player data is stored in memory and is lost when the application closes.
- No database or file-based storage is implemented yet.
- Player statistics are limited to the information entered by the user.

## Purpose

This project was created as a beginner Python project to practice object-oriented programming, data structures, loops, conditional statements, functions, and exception handling.