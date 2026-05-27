import tkinter as tk
from tkinter import messagebox
import math

#--------
#Tic tac toe GUI
#--------

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title('Tic tac toe')
        self.root.geometry('300x300')
        self.root.resizable(False, False)

        self.HUMAN = 'X'
        self.AI = 'O'

        self.board = [""] * 9
        self.buttons = []

        self.create_widgets()

    def create_widgets(self):
        title = tk.Label(self.root, text='Tic Tac Toe', font=('Arial', 24, "bold"), pady=10)
        title.pack()

        self.turn_label = tk.Label(
            self.root,
            text=f"Player {self.HUMAN}'s turn",
            font=('Arial', 16)
        )
        self.turn_label.pack(pady=10)

        board_frame = tk.Frame(self.root)
        board_frame.pack()

        for i in range(9):
            button = tk.Button(
                board_frame,
                text="",
                font=('Arial', 20, "bold"),
                width=3,
                height=1,
                command=lambda i = i: self.human_move(i)
            )
            button.grid(row=i // 3, column=i % 3, padx=5, pady=5)
            self.buttons.append(button)

        restart_btn = tk.Button(
            self.root,
            text="Restart Game",
            font=('Arial', 14),
            bg="#4CAF50",
            fg="white",
            command=self.reset_game
        )

        restart_btn.pack(pady=20)

    # -----------------------------------
    # HUMAN MOVE
    # -----------------------------------

    def human_move(self, index):
        if self.board[index] != "":
            return

        self.make_move(index, self.HUMAN)

        if self.check_game_over():
            return

        self.turn_label.config(text="AI Thinking")

        #Small delay for realism
        self.root.after(500, self.ai_move)

    # -----------------------------------
    # AI MOVE
    # -----------------------------------
    def ai_move(self):
        best_score = -math.inf
        best_move = None

        for i in range(9):
            if self.board[i] == '':
                self.board[i] = self.AI

                score = self.minimax(
                    self.board,
                    0,
                    False
                )

                self.board[i] = ""

                if score > best_score:
                    best_score = score
                    best_move = i

        if best_move is not None:
            self.make_move(best_move, self.AI)

        self.check_game_over()

        if not self.is_board_full():
            self.turn_label.config(text="Your turn X")

    # -----------------------------------
    # MAKE MOVE
    # -----------------------------------
    def make_move(self, index, player):
        self.board[index] = player

        self.buttons[index].config(text=player)

    # -----------------------------------
    # HUMAN MOVE
    # -----------------------------------

    def minimax(self, board, depth, is_maximizing):
        winner = self.get_winner()
        # Terminal states
        if winner == self.AI:
            return 10 - depth
        elif winner == self.HUMAN:
            return depth - 10
        elif self.is_board_full():
            return 0

        #AI maximizing
        if is_maximizing:
            best_score = -math.inf

            for i in range(9):
                if board[i] == '':
                    board[i] = self.AI

                    score = self.minimax(
                        board,
                        depth + 1,
                        False
                    )

                    board[i] = ""
                    best_score = max(score, best_score)

            return best_score
        else:
            best_score = math.inf
            for i in range(9):
                if board[i] == '':
                    board[i] = self.HUMAN

                    score = self.minimax(
                        board,
                        depth + 1,
                        True
                    )

                    board[i] = ""

                    best_score = min(score, best_score)

            return best_score
        # -----------------------------------
        # CHECK WINNER
        # -----------------------------------

    def get_winner(self):

        winning_combinations = [
                [0, 1, 2],
                [3, 4, 5],
                [6, 7, 8],
                [0, 3, 6],
                [1, 4, 7],
                [2, 5, 8],
                [0, 4, 8],
                [2, 4, 6]
            ]

        for combo in winning_combinations:
            a, b, c = combo

            if self.board[a] == self.board[b] == self.board[c] != "":
                return self.board[a]

        return None
        # -----------------------------------
        # GAME OVER CHECK
        # -----------------------------------

    def check_game_over(self):
            winner = self.get_winner()

            if winner:
                self.highlight_winner()

                if winner == self.HUMAN:
                    messagebox.showinfo("Game over", "You win")

                else:
                    messagebox.showinfo("Game over", "You loose")

                self.disable_buttons()
                return True

            elif self.is_board_full():
                messagebox.showinfo("Game over", "It is draw")

                self.disable_buttons()
                return True

            return False

        # -----------------------------------
        # BOARD FULL
        # -----------------------------------

    def is_board_full(self):
            return "" not in self.board

        # -----------------------------------
        # HIGHLIGHT WINNER
        # -----------------------------------
    def highlight_winner(self):
            winning_combinations = [
                [0, 1, 2],
                [3, 4, 5],
                [6, 7, 8],
                [0, 3, 6],
                [1, 4, 7],
                [2, 5, 8],
                [0, 4, 8],
                [2, 4, 6]
            ]
            for combo in winning_combinations:
                a, b, c = combo
                if (
                    self.board[a] == self.board[b] == self.board[c] != ""
                ):
                    for idx in combo:
                        self.buttons[idx].config(bg="lightgreen")

        # -----------------------------------
        # DISABLE BUTTONS
        # -----------------------------------
    def disable_buttons(self):
        for button in self.buttons:
            button.config(state="disabled")

    # -----------------------------------
    # RESET GAME
    # -----------------------------------

    def reset_game(self):
            self.board = [""] * 9
            self.turn_label.config(text="Your turn X")

            for button in self.buttons:
                button.config(text="", state="normal", bg="SystemButtonFace")


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()


# See PyCharm help at https://www.jetbrains.com/help/pycharm/
