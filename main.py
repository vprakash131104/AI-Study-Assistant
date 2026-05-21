import random
import time
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import messagebox


# -----------------------------
# File paths and app constants
# -----------------------------
APP_DIR = Path(__file__).parent
DATA_DIR = APP_DIR / "data"
NOTES_FILE = DATA_DIR / "notes.txt"
SCORES_FILE = DATA_DIR / "scores.txt"

APP_TITLE = "AI Study Assistant"
WINDOW_SIZE = "1080x680"

COLORS = {
    "bg": "#0f172a",
    "panel": "#111827",
    "panel_light": "#1f2937",
    "card": "#182235",
    "text": "#f8fafc",
    "muted": "#94a3b8",
    "primary": "#38bdf8",
    "primary_dark": "#0284c7",
    "success": "#22c55e",
    "warning": "#f59e0b",
    "danger": "#ef4444",
    "border": "#334155",
}

FONT_TITLE = ("Segoe UI", 28, "bold")
FONT_HEADING = ("Segoe UI", 18, "bold")
FONT_BODY = ("Segoe UI", 11)
FONT_SMALL = ("Segoe UI", 9)


# -----------------------------
# Sample data using lists/dicts
# -----------------------------
MOTIVATION_QUOTES = [
    "Small progress every day adds up to big results.",
    "The expert in anything was once a beginner.",
    "Focus on being productive instead of busy.",
    "Discipline is choosing what you want most over what you want now.",
    "Success is the sum of small efforts repeated daily.",
    "Do not stop until you are proud.",
]

QUIZ_QUESTIONS = [
    {
        "question": "Which Python data type stores key-value pairs?",
        "options": ["List", "Dictionary", "Tuple", "String"],
        "answer": "Dictionary",
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["func", "define", "def", "function"],
        "answer": "def",
    },
    {
        "question": "What does GUI stand for?",
        "options": [
            "Graphical User Interface",
            "General User Input",
            "Global Utility Interface",
            "Graphical Utility Internet",
        ],
        "answer": "Graphical User Interface",
    },
    {
        "question": "Which module is commonly used for Python GUI applications?",
        "options": ["NumPy", "Tkinter", "Pandas", "Matplotlib"],
        "answer": "Tkinter",
    },
    {
        "question": "Which mode is used to append data to a file?",
        "options": ["r", "w", "a", "x"],
        "answer": "a",
    },
    {
        "question": "Which collection type is ordered and changeable?",
        "options": ["List", "Set", "FrozenSet", "None"],
        "answer": "List",
    },
    {
        "question": "What is the extension of a Python file?",
        "options": [".java", ".py", ".html", ".cpp"],
        "answer": ".py",
    },
    {
        "question": "Which statement handles exceptions in Python?",
        "options": ["try-except", "if-else", "for-in", "class-object"],
        "answer": "try-except",
    },
]


# -----------------------------
# Helper functions
# -----------------------------
def setup_files():
    """Create the data folder and required text files if missing."""
    DATA_DIR.mkdir(exist_ok=True)
    NOTES_FILE.touch(exist_ok=True)
    SCORES_FILE.touch(exist_ok=True)


def read_text_file(file_path):
    """Read a text file safely and return its content."""
    try:
        return file_path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return ""


def append_text_file(file_path, text):
    """Append text to a file using UTF-8 encoding."""
    with file_path.open("a", encoding="utf-8") as file:
        file.write(text)


def format_seconds(total_seconds):
    """Convert seconds into HH:MM:SS format."""
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


# -----------------------------
# Reusable UI widgets
# -----------------------------
class ModernButton(tk.Button):
    """A styled button used throughout the app."""

    def __init__(self, master, text, command=None, color=None, **kwargs):
        super().__init__(
            master,
            text=text,
            command=command,
            bg=color or COLORS["primary_dark"],
            fg=COLORS["text"],
            activebackground=COLORS["primary"],
            activeforeground=COLORS["bg"],
            bd=0,
            relief="flat",
            cursor="hand2",
            font=("Segoe UI", 10, "bold"),
            padx=18,
            pady=10,
            **kwargs,
        )


class AIStudyAssistant(tk.Tk):
    """Main application class that controls navigation and app state."""

    def __init__(self):
        super().__init__()
        setup_files()

        self.title(APP_TITLE)
        self.geometry(WINDOW_SIZE)
        self.minsize(980, 620)
        self.configure(bg=COLORS["bg"])

        self.current_frame = None
        self.timer_running = False
        self.timer_start_time = None
        self.total_study_seconds = 0
        self.timer_after_id = None

        self.quiz_questions = []
        self.quiz_index = 0
        self.quiz_score = 0
        self.selected_answer = tk.StringVar()

        self.build_layout()
        self.show_dashboard()

    def build_layout(self):
        """Create sidebar navigation and the main content area."""
        self.sidebar = tk.Frame(self, bg=COLORS["panel"], width=240)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        brand = tk.Label(
            self.sidebar,
            text="AI Study\nAssistant",
            bg=COLORS["panel"],
            fg=COLORS["text"],
            font=("Segoe UI", 22, "bold"),
            justify="left",
        )
        brand.pack(anchor="w", padx=24, pady=(30, 8))

        tagline = tk.Label(
            self.sidebar,
            text="Smart study companion",
            bg=COLORS["panel"],
            fg=COLORS["muted"],
            font=FONT_SMALL,
        )
        tagline.pack(anchor="w", padx=24, pady=(0, 28))

        nav_items = [
            ("🏠  Dashboard", self.show_dashboard),
            ("📝  Notes Saver", self.show_notes),
            ("🧠  Quiz System", self.show_quiz),
            ("⏱  Study Timer", self.show_timer),
            ("✨  Motivation", self.show_motivation),
            ("📊  Progress", self.show_progress),
        ]

        for text, command in nav_items:
            button = tk.Button(
                self.sidebar,
                text=text,
                command=command,
                bg=COLORS["panel"],
                fg=COLORS["text"],
                activebackground=COLORS["panel_light"],
                activeforeground=COLORS["primary"],
                bd=0,
                anchor="w",
                cursor="hand2",
                font=("Segoe UI", 11, "bold"),
                padx=24,
                pady=14,
            )
            button.pack(fill="x")

        footer = tk.Label(
            self.sidebar,
            text="Made with Python + Tkinter",
            bg=COLORS["panel"],
            fg=COLORS["muted"],
            font=FONT_SMALL,
        )
        footer.pack(side="bottom", pady=22)

        self.content = tk.Frame(self, bg=COLORS["bg"])
        self.content.pack(side="right", expand=True, fill="both")

    def clear_content(self):
        """Remove the active page before opening another page."""
        if self.timer_after_id:
            self.after_cancel(self.timer_after_id)
            self.timer_after_id = None

        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = tk.Frame(self.content, bg=COLORS["bg"])
        self.current_frame.pack(expand=True, fill="both", padx=34, pady=30)
        return self.current_frame

    def page_header(self, parent, title, subtitle):
        """Create a consistent heading section for every page."""
        tk.Label(parent, text=title, bg=COLORS["bg"], fg=COLORS["text"], font=FONT_TITLE).pack(
            anchor="w"
        )
        tk.Label(parent, text=subtitle, bg=COLORS["bg"], fg=COLORS["muted"], font=FONT_BODY).pack(
            anchor="w", pady=(4, 24)
        )

    def create_card(self, parent, title, value, accent):
        """Create a dashboard statistics card."""
        card = tk.Frame(parent, bg=COLORS["card"], highlightbackground=COLORS["border"], highlightthickness=1)
        card.pack(side="left", expand=True, fill="both", padx=8)
        tk.Label(card, text=title, bg=COLORS["card"], fg=COLORS["muted"], font=FONT_BODY).pack(
            anchor="w", padx=20, pady=(18, 6)
        )
        tk.Label(card, text=value, bg=COLORS["card"], fg=accent, font=("Segoe UI", 24, "bold")).pack(
            anchor="w", padx=20, pady=(0, 18)
        )

    # -----------------------------
    # Dashboard
    # -----------------------------
    def show_dashboard(self):
        frame = self.clear_content()
        self.page_header(
            frame,
            "Dashboard",
            "A clean home page to manage notes, quizzes, focus time, motivation, and progress.",
        )

        stats = tk.Frame(frame, bg=COLORS["bg"])
        stats.pack(fill="x", pady=(0, 24))

        notes_count = len([line for line in read_text_file(NOTES_FILE).splitlines() if line.startswith("[")])
        scores_count = len([line for line in read_text_file(SCORES_FILE).splitlines() if line.strip()])

        self.create_card(stats, "Saved Notes", str(notes_count), COLORS["primary"])
        self.create_card(stats, "Quiz Attempts", str(scores_count), COLORS["success"])
        self.create_card(stats, "Study Time", format_seconds(self.total_study_seconds), COLORS["warning"])

        quick_panel = tk.Frame(frame, bg=COLORS["panel"], padx=24, pady=22)
        quick_panel.pack(fill="both", expand=True)

        tk.Label(
            quick_panel,
            text="Quick Actions",
            bg=COLORS["panel"],
            fg=COLORS["text"],
            font=FONT_HEADING,
        ).pack(anchor="w", pady=(0, 16))

        grid = tk.Frame(quick_panel, bg=COLORS["panel"])
        grid.pack(fill="x")

        actions = [
            ("📝 Add Notes", self.show_notes, COLORS["primary_dark"]),
            ("🧠 Start Quiz", self.show_quiz, COLORS["success"]),
            ("⏱ Open Timer", self.show_timer, COLORS["warning"]),
            ("📊 View Progress", self.show_progress, "#8b5cf6"),
        ]

        for index, (text, command, color) in enumerate(actions):
            button = ModernButton(grid, text=text, command=command, color=color)
            button.grid(row=0, column=index, padx=8, pady=8, sticky="ew")
            grid.columnconfigure(index, weight=1)

        quote = random.choice(MOTIVATION_QUOTES)
        tk.Label(
            quick_panel,
            text=f'"{quote}"',
            bg=COLORS["panel"],
            fg=COLORS["primary"],
            font=("Segoe UI", 16, "italic"),
            wraplength=720,
        ).pack(anchor="w", pady=(38, 0))

    # -----------------------------
    # Notes Saver
    # -----------------------------
    def show_notes(self):
        frame = self.clear_content()
        self.page_header(frame, "Notes Saver", "Write important study points and save them in a text file.")

        input_box = tk.Text(
            frame,
            height=8,
            bg=COLORS["panel"],
            fg=COLORS["text"],
            insertbackground=COLORS["text"],
            bd=0,
            padx=16,
            pady=14,
            font=FONT_BODY,
            wrap="word",
        )
        input_box.pack(fill="x", pady=(0, 14))

        buttons = tk.Frame(frame, bg=COLORS["bg"])
        buttons.pack(fill="x", pady=(0, 18))

        ModernButton(buttons, "Save Note", command=lambda: self.save_note(input_box)).pack(side="left")
        ModernButton(buttons, "Clear", command=lambda: input_box.delete("1.0", "end"), color=COLORS["panel_light"]).pack(
            side="left", padx=10
        )

        tk.Label(frame, text="Saved Notes", bg=COLORS["bg"], fg=COLORS["text"], font=FONT_HEADING).pack(
            anchor="w", pady=(8, 8)
        )

        notes_display = tk.Text(
            frame,
            bg=COLORS["panel"],
            fg=COLORS["text"],
            bd=0,
            padx=16,
            pady=14,
            font=FONT_BODY,
            wrap="word",
        )
        notes_display.pack(fill="both", expand=True)
        notes_display.insert("1.0", read_text_file(NOTES_FILE) or "No notes saved yet.")
        notes_display.config(state="disabled")

    def save_note(self, input_box):
        """Save note text with date and time."""
        note = input_box.get("1.0", "end").strip()
        if not note:
            messagebox.showwarning("Empty Note", "Please write a note before saving.")
            return

        timestamp = datetime.now().strftime("%d-%m-%Y %I:%M %p")
        append_text_file(NOTES_FILE, f"[{timestamp}]\n{note}\n\n")
        messagebox.showinfo("Saved", "Your note has been saved successfully.")
        self.show_notes()

    # -----------------------------
    # Quiz System
    # -----------------------------
    def show_quiz(self):
        frame = self.clear_content()
        self.page_header(frame, "Quiz System", "Answer random multiple-choice questions and save your score.")

        self.quiz_questions = random.sample(QUIZ_QUESTIONS, k=min(5, len(QUIZ_QUESTIONS)))
        self.quiz_index = 0
        self.quiz_score = 0
        self.selected_answer.set("")

        self.quiz_area = tk.Frame(frame, bg=COLORS["panel"], padx=28, pady=24)
        self.quiz_area.pack(fill="both", expand=True)
        self.load_question()

    def load_question(self):
        """Load the current question into the quiz page."""
        for widget in self.quiz_area.winfo_children():
            widget.destroy()

        question_data = self.quiz_questions[self.quiz_index]

        tk.Label(
            self.quiz_area,
            text=f"Question {self.quiz_index + 1} of {len(self.quiz_questions)}",
            bg=COLORS["panel"],
            fg=COLORS["primary"],
            font=("Segoe UI", 12, "bold"),
        ).pack(anchor="w")

        tk.Label(
            self.quiz_area,
            text=question_data["question"],
            bg=COLORS["panel"],
            fg=COLORS["text"],
            font=("Segoe UI", 18, "bold"),
            wraplength=720,
            justify="left",
        ).pack(anchor="w", pady=(12, 22))

        self.selected_answer.set("")
        for option in question_data["options"]:
            radio = tk.Radiobutton(
                self.quiz_area,
                text=option,
                value=option,
                variable=self.selected_answer,
                bg=COLORS["panel"],
                fg=COLORS["text"],
                selectcolor=COLORS["panel_light"],
                activebackground=COLORS["panel"],
                activeforeground=COLORS["primary"],
                font=FONT_BODY,
                cursor="hand2",
            )
            radio.pack(anchor="w", pady=7)

        ModernButton(self.quiz_area, "Next Question", command=self.check_answer).pack(anchor="w", pady=(26, 0))

    def check_answer(self):
        """Validate selected answer and move to the next question."""
        if not self.selected_answer.get():
            messagebox.showwarning("Select Answer", "Please choose an option.")
            return

        correct_answer = self.quiz_questions[self.quiz_index]["answer"]
        if self.selected_answer.get() == correct_answer:
            self.quiz_score += 1

        self.quiz_index += 1

        if self.quiz_index < len(self.quiz_questions):
            self.load_question()
        else:
            self.finish_quiz()

    def finish_quiz(self):
        """Show final quiz score and save it to the progress file."""
        total = len(self.quiz_questions)
        score_line = f"{datetime.now().strftime('%d-%m-%Y %I:%M %p')} - Score: {self.quiz_score}/{total}\n"
        append_text_file(SCORES_FILE, score_line)

        for widget in self.quiz_area.winfo_children():
            widget.destroy()

        tk.Label(
            self.quiz_area,
            text="Quiz Completed!",
            bg=COLORS["panel"],
            fg=COLORS["success"],
            font=("Segoe UI", 26, "bold"),
        ).pack(anchor="w", pady=(0, 12))

        tk.Label(
            self.quiz_area,
            text=f"Your Score: {self.quiz_score} / {total}",
            bg=COLORS["panel"],
            fg=COLORS["text"],
            font=("Segoe UI", 18, "bold"),
        ).pack(anchor="w", pady=(0, 24))

        ModernButton(self.quiz_area, "Try Again", command=self.show_quiz).pack(side="left")
        ModernButton(self.quiz_area, "View Progress", command=self.show_progress, color=COLORS["success"]).pack(
            side="left", padx=10
        )

    # -----------------------------
    # Study Timer
    # -----------------------------
    def show_timer(self):
        frame = self.clear_content()
        self.page_header(frame, "Study Timer", "Track focused study sessions using a simple start-stop timer.")

        timer_panel = tk.Frame(frame, bg=COLORS["panel"], padx=40, pady=40)
        timer_panel.pack(fill="both", expand=True)

        self.timer_label = tk.Label(
            timer_panel,
            text=format_seconds(self.total_study_seconds),
            bg=COLORS["panel"],
            fg=COLORS["primary"],
            font=("Segoe UI", 56, "bold"),
        )
        self.timer_label.pack(pady=(25, 28))

        buttons = tk.Frame(timer_panel, bg=COLORS["panel"])
        buttons.pack()

        ModernButton(buttons, "Start", command=self.start_timer, color=COLORS["success"]).pack(side="left", padx=8)
        ModernButton(buttons, "Stop", command=self.stop_timer, color=COLORS["danger"]).pack(side="left", padx=8)
        ModernButton(buttons, "Reset", command=self.reset_timer, color=COLORS["panel_light"]).pack(side="left", padx=8)

        tk.Label(
            timer_panel,
            text="Tip: Use this timer during coding practice, revision, or project documentation work.",
            bg=COLORS["panel"],
            fg=COLORS["muted"],
            font=FONT_BODY,
        ).pack(pady=(36, 0))

        self.update_timer_display()

    def start_timer(self):
        """Start the timer if it is not already running."""
        if not self.timer_running:
            self.timer_running = True
            self.timer_start_time = time.time()
            self.update_timer_display()

    def stop_timer(self):
        """Stop the timer and add the elapsed time to total study seconds."""
        if self.timer_running:
            elapsed = int(time.time() - self.timer_start_time)
            self.total_study_seconds += elapsed
            self.timer_running = False
            self.timer_start_time = None
            self.update_timer_display()

    def reset_timer(self):
        """Reset the current timer session."""
        self.timer_running = False
        self.timer_start_time = None
        self.total_study_seconds = 0
        self.update_timer_display()

    def update_timer_display(self):
        """Refresh the timer label every second while running."""
        if not hasattr(self, "timer_label") or not self.timer_label.winfo_exists():
            return

        current_seconds = self.total_study_seconds
        if self.timer_running:
            current_seconds += int(time.time() - self.timer_start_time)

        self.timer_label.config(text=format_seconds(current_seconds))
        self.timer_after_id = self.after(1000, self.update_timer_display)

    # -----------------------------
    # Motivation Quotes
    # -----------------------------
    def show_motivation(self):
        frame = self.clear_content()
        self.page_header(frame, "Motivation Quotes", "Generate a random quote whenever you need a quick push.")

        quote_panel = tk.Frame(frame, bg=COLORS["panel"], padx=38, pady=38)
        quote_panel.pack(fill="both", expand=True)

        quote_label = tk.Label(
            quote_panel,
            text=random.choice(MOTIVATION_QUOTES),
            bg=COLORS["panel"],
            fg=COLORS["text"],
            font=("Segoe UI", 24, "bold"),
            wraplength=720,
            justify="left",
        )
        quote_label.pack(anchor="w", pady=(40, 24))

        def change_quote():
            quote_label.config(text=random.choice(MOTIVATION_QUOTES))

        ModernButton(quote_panel, "New Quote", command=change_quote).pack(anchor="w")

    # -----------------------------
    # Progress Tracker
    # -----------------------------
    def show_progress(self):
        frame = self.clear_content()
        self.page_header(frame, "Progress Tracker", "Review previous quiz scores saved using file handling.")

        scores = read_text_file(SCORES_FILE).strip()

        progress_panel = tk.Frame(frame, bg=COLORS["panel"], padx=24, pady=22)
        progress_panel.pack(fill="both", expand=True)

        tk.Label(
            progress_panel,
            text="Previous Quiz Scores",
            bg=COLORS["panel"],
            fg=COLORS["text"],
            font=FONT_HEADING,
        ).pack(anchor="w", pady=(0, 14))

        scores_display = tk.Text(
            progress_panel,
            bg=COLORS["card"],
            fg=COLORS["text"],
            bd=0,
            padx=16,
            pady=14,
            font=FONT_BODY,
            wrap="word",
        )
        scores_display.pack(fill="both", expand=True)
        scores_display.insert("1.0", scores if scores else "No quiz scores saved yet. Complete a quiz to see progress.")
        scores_display.config(state="disabled")


if __name__ == "__main__":
    app = AIStudyAssistant()
    app.mainloop()
