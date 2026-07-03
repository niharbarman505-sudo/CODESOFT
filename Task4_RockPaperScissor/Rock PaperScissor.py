import tkinter as tk
from tkinter import messagebox, simpledialog, scrolledtext
import random
from datetime import datetime


class RockPaperScissorsPro:

    def __init__(self, root):

        self.root = root
        self.root.title("🎮 Smart Rock Paper Scissors Pro")
        self.root.geometry("700x750")
        self.root.config(bg="#1e1e2e")

        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.exit_game
        )
        self.user_name = simpledialog.askstring(
            "Player Information",
            "Enter Your Name:"
        )

        if not self.user_name:
            self.user_name = "Unknown Player"

        match_choice = simpledialog.askstring(
            "Match Mode",
            "Choose Match Type:\n\n1 = Best of 3\n2 = Best of 5"
        )

        if match_choice == "2":
            self.match_target = 3
            self.match_name = "Best of 5"

        else:
            self.match_target = 2
            self.match_name = "Best of 3"

        self.choices = [
            "Rock",
            "Paper",
            "Scissors"
        ]

        self.user_score = 0
        self.computer_score = 0
        self.tie_count = 0
        self.round_number = 0

        self.history = []

        self.start_time = datetime.now()

        self.title_label = tk.Label(
            root,
            text=(
                f"Rock Paper Scissors Pro\n"
                f"{self.user_name}\n"
                f"{self.match_name}"
            ),
            font=("Helvetica", 22, "bold"),
            bg="#1e1e2e",
            fg="#00ffff"
        )

        self.title_label.pack(pady=20)

        # -------------------------
        # Status
        # -------------------------
        self.status_label = tk.Label(
            root,
            text="Choose Your Move",
            font=("Helvetica", 16),
            bg="#1e1e2e",
            fg="#ffcc00"
        )

        self.status_label.pack(pady=10)

        # -------------------------
        # Buttons Frame
        # -------------------------
        self.button_frame = tk.Frame(
            root,
            bg="#1e1e2e"
        )

        self.button_frame.pack(pady=20)

        # Rock
        tk.Button(
            self.button_frame,
            text="✊ Rock",
            width=12,
            font=("Helvetica", 14, "bold"),
            bg="#2c2c54",
            fg="white",
            command=lambda: self.play("Rock")
        ).grid(
            row=0,
            column=0,
            padx=10
        )

        # Paper
        tk.Button(
            self.button_frame,
            text="✋ Paper",
            width=12,
            font=("Helvetica", 14, "bold"),
            bg="#2c2c54",
            fg="white",
            command=lambda: self.play("Paper")
        ).grid(
            row=0,
            column=1,
            padx=10
        )

        # Scissors
        tk.Button(
            self.button_frame,
            text="✌ Scissors",
            width=12,
            font=("Helvetica", 14, "bold"),
            bg="#2c2c54",
            fg="white",
            command=lambda: self.play("Scissors")
        ).grid(
            row=0,
            column=2,
            padx=10
        )

        # -------------------------
        # Result Label
        # -------------------------
        self.result_label = tk.Label(
            root,
            text="",
            font=("Helvetica", 16),
            bg="#1e1e2e",
            fg="#00ff99"
        )

        self.result_label.pack(
            pady=20
        )

        # -------------------------
        # Scoreboard
        # -------------------------
        self.score_label = tk.Label(
            root,
            text=(
                "Your Score: 0\n"
                "Computer Score: 0\n"
                "Ties: 0"
            ),
            font=("Helvetica", 15, "bold"),
            bg="#1e1e2e",
            fg="white"
        )

        self.score_label.pack(
            pady=10
        )

        # -------------------------
        # Statistics
        # -------------------------
        self.stats_label = tk.Label(
            root,
            text=(
                "Rounds Played: 0\n"
                "Win Rate: 0%"
            ),
            font=("Helvetica", 14),
            bg="#1e1e2e",
            fg="#ffcc00"
        )

        self.stats_label.pack(
            pady=10
        )

        # -------------------------
        # Control Buttons
        # -------------------------
        self.control_frame = tk.Frame(
            root,
            bg="#1e1e2e"
        )

        self.control_frame.pack(
            pady=20
        )

        tk.Button(
            self.control_frame,
            text="View History",
            font=("Helvetica", 12, "bold"),
            bg="#00ffff",
            fg="black",
            command=self.view_history
        ).grid(
            row=0,
            column=0,
            padx=5
        )

        tk.Button(
            self.control_frame,
            text="Reset Match",
            font=("Helvetica", 12, "bold"),
            bg="#00ffff",
            fg="black",
            command=self.reset_match
        ).grid(
            row=0,
            column=1,
            padx=5
        )

        tk.Button(
            self.control_frame,
            text="Exit",
            font=("Helvetica", 12, "bold"),
            bg="red",
            fg="white",
            command=self.exit_game
        ).grid(
            row=0,
            column=2,
            padx=5
        )
            # -------------------------
    # Play Game
    # -------------------------
    def play(self, user_choice):

        computer_choice = random.choice(self.choices)

        self.round_number += 1

        # Determine Winner
        if user_choice == computer_choice:

            result = "Tie"
            self.tie_count += 1

        elif (
            (user_choice == "Rock" and computer_choice == "Scissors")
            or
            (user_choice == "Paper" and computer_choice == "Rock")
            or
            (user_choice == "Scissors" and computer_choice == "Paper")
        ):

            result = "You Win"
            self.user_score += 1

        else:

            result = "Computer Wins"
            self.computer_score += 1

        # Update Result
        self.result_label.config(
            text=(
                f"You: {user_choice}\n"
                f"Computer: {computer_choice}\n\n"
                f"Result: {result}"
            )
        )

        # Update Scoreboard
        self.score_label.config(
            text=(
                f"Your Score: {self.user_score}\n"
                f"Computer Score: {self.computer_score}\n"
                f"Ties: {self.tie_count}"
            )
        )

        # Win Rate
        played = (
            self.user_score
            + self.computer_score
        )

        if played > 0:

            win_rate = (
                self.user_score
                / played
            ) * 100

        else:

            win_rate = 0

        self.stats_label.config(
            text=(
                f"Rounds Played: {self.round_number}\n"
                f"Win Rate: {win_rate:.1f}%"
            )
        )
        move_time = datetime.now().strftime(
            "%H:%M:%S"
        )

        self.history.append(
            (
                self.round_number,
                user_choice,
                computer_choice,
                result,
                move_time
            )
        )

        # Show Round Result
        messagebox.showinfo(
            "Round Result",
            result
        )
        self.check_match_winner()

    def check_match_winner(self):

        if self.user_score >= self.match_target:

            self.show_summary(
                "YOU WON THE MATCH!"
            )

        elif (
            self.computer_score
            >= self.match_target
        ):

            self.show_summary(
                "COMPUTER WON THE MATCH!"
            )
    def show_summary(self, winner):

        end_time = datetime.now()

        duration = (
            end_time - self.start_time
        ).total_seconds()

        summary = (
            f"🏆 {winner}\n\n"
            f"Player: {self.user_name}\n"
            f"Mode: {self.match_name}\n\n"
            f"Your Score: "
            f"{self.user_score}\n"
            f"Computer Score: "
            f"{self.computer_score}\n"
            f"Ties: "
            f"{self.tie_count}\n"
            f"Rounds Played: "
            f"{self.round_number}\n\n"
            f"Duration: "
            f"{duration:.1f} seconds"
        )

        self.save_history()

        self.save_leaderboard(
            winner
        )

        messagebox.showinfo(
            "Match Summary",
            summary
        )
    def view_history(self):

        history_window = tk.Toplevel(self.root)

        history_window.title("Match History")
        history_window.geometry("600x400")
        history_window.config(bg="#1e1e2e")

        text_area = scrolledtext.ScrolledText(
            history_window,
            font=("Consolas", 11),
            bg="#2c2c54",
            fg="white",
            wrap=tk.WORD
        )

        text_area.pack(
            fill=tk.BOTH,
            expand=True,
            padx=10,
            pady=10
        )

        if len(self.history) == 0:

            text_area.insert(
                tk.END,
                "No Match History Found!"
            )

        else:

            for item in self.history:

                text_area.insert(
                    tk.END,
                    f"Round {item[0]}\n"
                    f"You       : {item[1]}\n"
                    f"Computer  : {item[2]}\n"
                    f"Result    : {item[3]}\n"
                    f"Time       : {item[4]}\n"
                    f"{'-'*40}\n"
                )

        text_area.config(
            state="disabled"
        )

    def save_history(self):

        end_time = datetime.now()

        duration = (
            end_time - self.start_time
        ).total_seconds()

        with open(
            "game_history.txt",
            "a",
            encoding="utf-8"
        ) as file:

            file.write("\n")
            file.write("=" * 60 + "\n")

            file.write(
                f"Player Name : {self.user_name}\n"
            )

            file.write(
                f"Match Mode  : {self.match_name}\n"
            )

            file.write(
                f"Start Time  : "
                f"{self.start_time.strftime('%Y-%m-%d %H:%M:%S')}\n"
            )

            file.write(
                f"End Time    : "
                f"{end_time.strftime('%Y-%m-%d %H:%M:%S')}\n"
            )

            file.write(
                f"Duration    : "
                f"{duration:.1f} seconds\n"
            )

            file.write(
                f"Final Score : "
                f"You {self.user_score} - "
                f"{self.computer_score} Computer\n"
            )

            file.write(
                f"Ties        : "
                f"{self.tie_count}\n"
            )

            file.write("\nRound History:\n")

            for item in self.history:

                file.write(
                    f"Round {item[0]} | "
                    f"You: {item[1]} | "
                    f"Computer: {item[2]} | "
                    f"{item[3]} | "
                    f"{item[4]}\n"
                )

            file.write("=" * 60 + "\n")

    def save_leaderboard(self, winner):

        with open(
            "leaderboard.txt",
            "a",
            encoding="utf-8"
        ) as file:

            file.write(
                f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | "
                f"{self.user_name} | "
                f"{winner} | "
                f"{self.user_score}-"
                f"{self.computer_score}\n"
            )
    def reset_match(self):

        if self.history:

            self.save_history()

        self.user_score = 0
        self.computer_score = 0
        self.tie_count = 0
        self.round_number = 0

        self.history.clear()
        self.start_time = datetime.now()

        self.result_label.config(
            text=""
        )

        self.score_label.config(
            text=(
                "Your Score: 0\n"
                "Computer Score: 0\n"
                "Ties: 0"
            )
        )

        self.stats_label.config(
            text=(
                "Rounds Played: 0\n"
                "Win Rate: 0%"
            )
        )

        messagebox.showinfo(
            "Reset",
            "Match Reset Successfully!"
        )
    def exit_game(self):

        if self.history:

            self.save_history()

        answer = messagebox.askyesno(
            "Exit",
            "Do you want to exit the game?"
        )

        if answer:

            self.root.destroy()

if __name__ == "__main__":

    root = tk.Tk()

    game = RockPaperScissorsPro(root)

    root.mainloop()
