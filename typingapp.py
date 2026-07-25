import random
import time
from tkinter import *
from tkinter import ttk
from sentences import *


class Typingapp:
    def __init__(self, root):

        #Settings for the window
        self.root = root
        self.root.geometry("1100x650")
        self.root.configure(bg="#111827")
        self.root.title("Typing Speed Test Pro")

        # Header Frame
        self.header_frame = Frame(self.root, bg="#0F172A", height=70)
        self.header_frame.pack(fill="x")

        # Main Frame
        self.main_frame = Frame(self.root, bg="#111827")
        self.main_frame.pack(fill="both", expand=True)

        # Left Dashboard
        self.left_frame = Frame(
            self.main_frame,
            bg="#1F2937",
            width=230
        )

        self.left_frame.pack(side=LEFT, fill="y")
        self.left_frame.pack_propagate(False)

        # Right Typing Area
        self.right_frame = Frame(
            self.main_frame,
            bg="#111827"
        )

        self.right_frame.pack(side=RIGHT, fill="both", expand=True)

        Label(
            self.header_frame,
            text="⌨ Typing Speed Test Pro",
            bg="#0F172A",
            fg="white",
            font=("Segoe UI", 20, "bold")
        ).pack(pady=15)




        #----------------------

        self.difficulty = StringVar()
        self.difficulty.set("Easy")
        self.start_time = None
        self.end_time = None
        self.wpm = None
        self.accuracy = None
        self.time_taken = None
        self.words = None
        self.accuracy = None

        self.timer = 30

        self.total_correct_words = 0
        self.total_wrong_words = 0
        self.total_typed_words = 0

        self.choose_sentence()

        # User should see this, start typing
        self.sentence_frame = Frame(
            self.right_frame,
            bg="#1F2937",
            padx=20,
            pady=20
        )

        self.sentence_frame.pack(fill="x", padx=30, pady=(30, 15))

        self.label = Label(
            self.sentence_frame,
            text=self.target,
            bg="#1F2937",
            fg="white",
            font=("Segoe UI", 15),
            wraplength=650,
            justify="left"
        )

        self.label.pack(anchor="w")

        self.progress = ttk.Progressbar(
            self.right_frame,
            orient="horizontal",
            length=500,
            mode="determinate"
        )

        self.progress.pack(pady=15)

        # User Input Box
        self.entry_frame = Frame(
            self.right_frame,
            bg="#374151",
            padx=3,
            pady=3
        )

        self.entry_frame.pack(fill="x", padx=30)

        self.entry = Entry(
            self.entry_frame,
            font=("Segoe UI", 15),
            relief=FLAT,
            bd=0,
            bg="#F9FAFB",
            fg="#111827",
            insertbackground="#111827"
        )

        self.entry.pack(fill="x", ipady=10)

        self.entry.bind("<KeyRelease>", self.check_typing)

        # Timer Label
        self.timer_label = Label(
            self.left_frame,
            text=f"Time Left: ",
            font=("Arial", 14, "bold"),
            fg="red",
            bg="black"
        )
        self.timer_label.pack(pady=10)

        # result section
        self.time_label = self.create_card("⏱ Time")

        self.wpm_label = self.create_card("📈 WPM")

        self.accuracy_label = self.create_card("🎯 Accuracy")

        # Restart Button
        self.restart_btn = Button(
            self.left_frame,
            text="Restart Test",
            command=self.restart,
            font=("Segoe UI", 13, "bold"),
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            activeforeground="white",
            relief=FLAT,
            cursor="hand2"
        )

        self.restart_btn.pack(fill="x", padx=15, pady=12)

        # Correct Words
        self.correct_label = self.create_card("✅ Correct")

        # Wrong Words
        self.wrong_label = self.create_card("❌ Wrong")

        # Total Typed Words
        self.total_label = self.create_card("📝 Total Words")

        # Difficulty Label
        self.difficulty_label = Label(
            self.left_frame,
            text="Select Difficulty",
            font=("Arial", 12, "bold"),
            fg="white",
            bg="black"
        )

        self.difficulty_label.pack(pady=(10, 5))

        # Dropdown Menu
        self.difficulty_menu = ttk.Combobox(
            self.left_frame,
            textvariable=self.difficulty,
            values=["Easy", "Medium", "Hard"],
            state="readonly",
            width=18,
            font=("Arial", 11)
        )

        self.difficulty_menu.current(0)

        self.difficulty_menu.pack(pady=5)

        self.difficulty_menu.bind(
            "<<ComboboxSelected>>",
            self.change_difficulty
        )

    def create_card(self, title):

        frame = Frame(
            self.left_frame,
            bg="#374151",
            padx=10,
            pady=6
        )

        frame.pack(fill="x", padx=20, pady=5)

        Label(
            frame,
            text=title,
            bg="#374151",
            fg="#9CA3AF",
            font=("Segoe UI", 15, "bold")
        ).pack(anchor="w")

        value = Label(
            frame,
            text="0",
            bg="#374151",
            fg="white",
            font=("Segoe UI", 9, "bold")
        )

        value.pack(anchor="w")

        return value


    def start(self):
        if self.start_time is None:
            self.start_time = time.time()
            self.countdown()

    def check_typing(self, event):

        if self.timer <= 0:
            return

        typed = self.entry.get()

        if self.start_time is None:
            self.start()

        if typed == self.target:
            self.calculate()

            self.next_sentence()

    def stop(self):
        if self.end_time is None:
            self.end_time = time.time()

    def next_sentence(self):

        self.entry.delete(0, END)

        self.choose_sentence()

        self.label.config(text=f"Type: {self.target}")

        self.entry.focus()

    def choose_sentence(self):

        if self.difficulty.get() == "Easy":
            self.target = random.choice(easy)

        elif self.difficulty.get() == "Medium":
            self.target = random.choice(medium)

        else:
            self.target = random.choice(hard)

    def change_difficulty(self, event):

        self.choose_sentence()

        self.label.config(text=f"Type: {self.target}")

        self.entry.delete(0, END)

    def restart(self):

        self.entry.config(state="normal")

        self.entry.delete(0, END)

        self.entry.focus()

        self.timer = 30

        self.start_time = None

        self.end_time = None

        self.time_taken = None

        self.wpm = None

        self.accuracy = None

        self.total_correct_words = 0

        self.total_wrong_words = 0

        self.total_typed_words = 0

        self.choose_sentence()

        self.label.config(text=f"Type: {self.target}")

        self.timer_label.config(text=f"Time Left: {self.timer}")

        self.time_label.config(text="Time:")

        self.wpm_label.config(text="WPM:")

        self.accuracy_label.config(text="Accuracy:")

        self.correct_label.config(text="Correct Words:")

        self.wrong_label.config(text="Wrong Words:")

        self.total_label.config(text="Total Typed Words:")

    def countdown(self):

        if self.timer >= 0:

            self.timer_label.config(text=f"Time Left: {self.timer}")

            self.timer -= 1

            self.progress["maximum"] = 30
            self.progress["value"] = self.timer

            self.root.after(1000, self.countdown)

        else:
            self.entry.config(state="disabled")

            self.stop()

            self.time_taken = self.end_time - self.start_time

            self.calculate(final=True)

            self.entry.config(state="disabled")

    def calculate(self, final=False):

        target = self.target
        typed = self.entry.get()

        target_words = target.split()
        typed_words = typed.split()

        correct_words = 0
        wrong_words = 0

        # Compare words
        for target_word, typed_word in zip(target_words, typed_words):

            if target_word == typed_word:
                correct_words += 1
            else:
                wrong_words += 1

        # Missing words
        if len(target_words) > len(typed_words):
            wrong_words += len(target_words) - len(typed_words)

        # Extra words
        elif len(typed_words) > len(target_words):
            wrong_words += len(typed_words) - len(target_words)

        # Save totals
        self.total_correct_words += correct_words
        self.total_wrong_words += wrong_words
        self.total_typed_words += len(typed_words)

        # Character Accuracy
        total = 0
        mistakes = 0

        for a, b in zip(target, typed):

            total += 1

            if a != b:
                mistakes += 1

        if total > 0:
            self.accuracy = round(((total - mistakes) / total) * 100, 2)

        if final:

            minutes = self.time_taken / 60

            if minutes > 0:
                self.wpm = round(self.total_typed_words / minutes, 2)
            else:
                self.wpm = 0

            self.time_label.config(
                text=f"Time: {round(self.time_taken, 2)} sec"
            )

            self.wpm_label.config(
                text=f"WPM: {self.wpm}"
            )

            self.accuracy_label.config(
                text=f"Accuracy: {self.accuracy}%"
            )

            self.correct_label.config(
                text=f"Correct Words: {self.total_correct_words}"
            )

            self.wrong_label.config(
                text=f"Wrong Words: {self.total_wrong_words}"
            )

            self.total_label.config(
                text=f"Total Typed Words: {self.total_typed_words}"
            )

            print("===== FINAL RESULT =====")
            print("Correct Words :", self.total_correct_words)
            print("Wrong Words   :", self.total_wrong_words)
            print("Typed Words   :", self.total_typed_words)
            print("Accuracy      :", self.accuracy)
            print("WPM           :", self.wpm)
