import random
import time
from tkinter import *

import sentences
from sentences import *




class Typingapp:
    def __init__(self, root, sentences):
        self.game_over = False
        self.root = root
        self.start_time = None
        self.end_time = None
        self.wpm = None
        self.accuracy = None
        self.time_taken = None
        self.words = None
        self.accuracy = None
        self.sentences = sentences
        self.timer = 30

        self.target = random.choice(self.sentences)

        # User should see this, start typing
        self.label = Label(self.root, text=f"Type: {self.target}", font=("Arial", 14), fg="white", bg="black")
        self.label.pack(pady=10)

        # User Input Box
        self.entry = Entry(self.root, font=("Arial", 14))
        self.entry.pack(pady=10)

        self.entry.bind("<KeyRelease>", self.check_typing)

        # Timer Label
        self.timer_label = Label(
            self.root,
            text=f"Time Left: ",
            font=("Arial", 14, "bold"),
            fg="red",
            bg="black"
        )
        self.timer_label.pack(pady=10)


        #result section
        self.time_label = Label(self.root, text=f"Time: ", font=("Arial", 12))
        self.time_label.pack(pady=5)

        self.wpm_label = Label(self.root, text=f"WPM:", font=("Arial", 12))
        self.wpm_label.pack(pady=5)

        self.accuracy_label = Label(self.root, text=f"Accuracy:", font=("Arial", 12))
        self.accuracy_label.pack(pady=5)

        # Restart Button
        self.restart_button = Button(
            self.root,
            text="Restart",
            font=("Arial", 12),
            command=self.restart
        )

        self.restart_button.pack(pady=10)

    def start(self):
        if self.start_time is None:
            self.start_time = time.time()
            self.countdown()

    def check_typing(self, event):

        typed = self.entry.get()

        if self.start_time is None:
            self.start()

        if typed == self.target:
            self.game_over = True
            self.stop()
            self.time_taken = (self.end_time - self.start_time)
            self.calculate()
            #print(self.time_taken)

    def stop(self):
        self.end_time = time.time()

    def restart(self):

        # Clear the entry box
        self.entry.delete(0, END)

        # Reset timer variables
        self.start_time = None
        self.end_time = None
        self.time_taken = None

        # Reset results
        self.wpm = None
        self.accuracy = None

        # Pick a new sentence
        self.target = random.choice(self.sentences)

        # Update sentence label
        self.label.config(text=f"Type: {self.target}")

        # Reset result labels
        self.time_label.config(text="Time:")
        self.wpm_label.config(text="WPM:")
        self.accuracy_label.config(text="Accuracy:")

        #timer reset
        self.timer = 30
        self.timer_label.config(text=f"Time Left: {self.timer}")
        self.game_over = False

        self.entry.config(state="normal")

        # Put cursor back in the entry box
        self.entry.focus()

    def countdown(self):

        if self.game_over:
            return

        if self.timer > 0:
            self.timer -= 1

            self.timer_label.config(text=f"Time Left: {self.timer}")

            self.root.after(1000, self.countdown)

        else:
            self.stop()
            self.calculate()
            self.entry.config(state="disabled")


    def calculate(self):
        total = 0
        mistakes = 0

        target = self.target
        typed = self.entry.get()

        for a, b in zip(target, typed):
            total += 1

            if a != b:
                mistakes += 1

        if total != 0:
            self.accuracy = (total - mistakes) / total * 100
            minutes = self.time_taken / 60
            self.words = len(typed.split())

            self.wpm = round(self.words / minutes, 2)


            #updates results in the window
            self.time_label.config(text=f"Time: {round(self.time_taken, 2)} sec")
            self.wpm_label.config(text=f"WPM: {self.wpm}")
            self.accuracy_label.config(text=f"Accuracy: {self.accuracy}%")
