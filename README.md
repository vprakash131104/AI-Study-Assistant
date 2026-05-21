# AI Study Assistant

A modern dark-theme Python desktop application built with Tkinter. It helps students save notes, take random quizzes, track study time, read motivation quotes, and review quiz progress.

## Folder Structure

```text
AI Study Assistant/
├── main.py
├── requirements.txt
├── README.md
└── data/
    ├── notes.txt
    └── scores.txt
```

The `data` folder and text files are created automatically when the app starts.

## Required Libraries

This project uses only Python standard libraries:

- `tkinter` for GUI
- `random` for random quiz questions and quotes
- `time` for study timer
- `datetime` for timestamps
- `pathlib` for clean file paths

No external package installation is required.

## How to Run

1. Install Python 3.10 or above.
2. Open a terminal in the project folder.
3. Run:

```bash
python main.py
```

If your system uses the Python launcher on Windows, you can also run:

```bash
py main.py
```

## Features

### 1. Notes Saver

- Students can type important notes.
- Notes are saved with date and time.
- Notes are stored in `data/notes.txt`.
- Saved notes can be viewed inside the application.

### 2. Quiz System

- Uses multiple-choice questions.
- Randomly selects questions for every quiz attempt.
- Shows score at the end.
- Saves the score in `data/scores.txt`.

### 3. Study Timer

- Start, stop, and reset buttons.
- Displays study duration in `HH:MM:SS` format.
- Useful for tracking focused study sessions.

### 4. Motivation Quotes

- Displays random motivational quotes.
- Includes a button to generate a new quote.

### 5. Progress Tracker

- Reads quiz scores from a text file.
- Displays previous quiz attempts.
- Helps students track improvement.

## Step-by-Step Code Explanation

1. `setup_files()` creates the `data` folder and required text files.
2. Lists and dictionaries store quiz questions and motivational quotes.
3. `AIStudyAssistant` is the main Tkinter window class.
4. The sidebar provides navigation between sections.
5. Each feature has its own method, such as `show_notes()`, `show_quiz()`, and `show_timer()`.
6. File handling is done using `read_text_file()` and `append_text_file()`.
7. The quiz system uses `random.sample()` to load random questions.
8. The timer uses `time.time()` and Tkinter's `after()` method to update every second.

## Viva / Interview Explanation

**Project name:** AI Study Assistant

**Project goal:**  
The goal of this project is to create a student-friendly desktop application that combines important study tools in one place.

**Why Python?**  
Python is beginner-friendly, readable, and suitable for GUI applications using Tkinter.

**Why Tkinter?**  
Tkinter is included with Python, so the project runs without installing extra libraries.

**Concepts used:**

- GUI programming
- Functions
- Classes
- Lists
- Dictionaries
- File handling
- Randomization
- Event-driven programming

**File handling explanation:**  
Notes and quiz scores are stored in text files. The app writes new notes and scores using append mode and reads them back for display.

**Quiz explanation:**  
Quiz questions are stored as dictionaries inside a list. Each dictionary contains a question, options, and the correct answer. The app randomly selects questions and compares the selected option with the correct answer.

**Timer explanation:**  
The study timer records the start time using `time.time()`. It calculates elapsed seconds and displays the duration in hours, minutes, and seconds.

**GUI explanation:**  
The app uses a dark theme, sidebar navigation, cards, modern buttons, and separate pages for each feature to make it feel like a real software product.

## Future Improvements

- Add login/signup for multiple students.
- Store data in SQLite instead of text files.
- Add subject-wise notes.
- Add custom quiz creation.
- Export notes and scores as PDF.
- Add charts for quiz progress.
- Add Pomodoro timer mode.
- Add AI-powered note summarization using an API.

## GitHub Upload Tips

- Add screenshots of the dashboard, quiz page, notes page, and progress page.
- Keep this README as the project explanation.
- Add a short demo video for placement presentation.
- Mention that the project demonstrates Python GUI, file handling, and clean beginner-friendly design.
