import tkinter as tk
import random


class RockPaperScissorsGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.geometry("350x420")

        self.choices = ["Rock", "Paper", "Scissors"]

        self.player_score = 0
        self.computer_score = 0
        self.tie_score = 0

        self.rolling = False
        self.roll_count = 0

        self.create_widgets()

    def create_widgets(self):
        tk.Label(self.root, text="Rock Paper Scissors",
                 font=("Arial", 18, "bold")).pack(pady=10)

        self.result_label = tk.Label(self.root, text="Make your choice!",
                                     font=("Arial", 12))
        self.result_label.pack(pady=10)

        self.choice_label = tk.Label(self.root, text="", font=("Arial", 11))
        self.choice_label.pack(pady=10)

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Rock", width=10,
                          command=self.choose_rock).pack(pady=5)

                tk.Button(btn_frame, text="Paper", width=10,
                          command=self.choose_paper).pack(pady=5)

                tk.Button(btn_frame, text="Scissors", width=10,
                          command=self.choose_scissors).pack(pady=5)

                self.score_label = tk.Label(self.root, text=self.get_score_text())
                self.score_label.pack(pady=15)

        def choose_rock(self):
            self.start_round("Rock")

        def choose_paper(self):
            self.start_round("Paper")

        def choose_scissors(self):
            self.start_round("Scissors")


root = tk.Tk()
RockPaperScissorsGame(root)
root.mainloop()

