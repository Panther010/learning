import tkinter as tk


class TicTacToe:
    GRID_SIZE = 3
    EMPTY_CELL = " "

    WIN_CONDITIONS = [
        [(0, 0), (0, 1), (0, 2)], [(1, 0), (1, 1), (1, 2)], [(2, 0), (2, 1), (2, 2)],
        [(0, 0), (1, 0), (2, 0)], [(0, 1), (1, 1), (2, 1)], [(0, 2), (1, 2), (2, 2)],
        [(0, 0), (1, 1), (2, 2)], [(0, 2), (1, 1), (2, 0)]
    ]

    def __init__(self, root: tk.Tk) -> None:
        self.board = root
        self.board.title("Tic Tac Toe")

        self.current_player = "X"
        self.counter = 0

        self.turn_label = tk.Label(self.board, text=f"{self.current_player}'s turn", font=("Arial", 18))
        self.turn_label.pack(padx=10, pady=10)

        self.status_label = tk.Label(self.board, text=f"", font=("Arial", 16))
        self.status_label.pack(pady=5)

        self.buttons: list[list[tk.Button | str]] = [[" "] * self.GRID_SIZE for _ in range(self.GRID_SIZE)]

    def reset_game(self):
        self.current_player = "X"
        self.counter = 0
        self.turn_label.config(text=f"{self.current_player}'s turn")
        self.status_label.config(text="")

        for r in range(self.GRID_SIZE):
            for c in range(self.GRID_SIZE):
                self.buttons[r][c].config(text=" ", state="normal", bg="white", highlightbackground="white")

    def check_wins(self):

        for line in self.WIN_CONDITIONS:
            r1, c1 = line[0]
            r2, c2 = line[1]
            r3, c3 = line[2]

            if (self.buttons[r1][c1]["text"] == self.current_player and
                self.buttons[r2][c2]["text"] == self.current_player and
                self.buttons[r3][c3]["text"] == self.current_player
            ):
                for r, c in line:
                    self.buttons[r][c].config(bg="lightgreen", highlightbackground="lightgreen", disabledforeground="black")
                return True
        return False

    def disable_board(self):
        for r in range(self.GRID_SIZE):
            for c in range(self.GRID_SIZE):
                self.buttons[r][c].config(state="disabled", disabledforeground="black")


    def user_input(self, row, col):

        if self.buttons[row][col]["text"] == " ":
            self.buttons[row][col].config(text=self.current_player)

            self.counter += 1
            self.status_label.config(text=f"")

            if self.counter >= 5:
                if self.check_wins():
                    self.status_label.config(text=f"Player {self.current_player} won the match", fg="blue")
                    self.turn_label.config(text="Game Over")
                    self.disable_board()
                    return

            if self.counter == 9:
                self.status_label.config(text=f"It's a tie! ", fg="blue")
                self.turn_label.config(text="Game Over")
                self.disable_board()
                return

            self.current_player = "O" if self.counter % 2 == 1 else "X"

            self.turn_label.config(text=f"{self.current_player}'s turn", font=("Arial", 18), fg="black")
        else:
            self.status_label.config(text="Spot taken! Pick another square.", fg="red")


    def main(self):
        frame = tk.Frame(self.board)
        frame.pack()

        for r in range(self.GRID_SIZE):
            for c in range(self.GRID_SIZE):
                btn = tk.Button(
                    frame,
                    text=" ",
                    font=("Arial", 24),
                    height=2,
                    width=5,
                    command=lambda row=r, col=c: self.user_input(row, col)
                )
                btn.grid(row=r, column=c)
                self.buttons[r][c] = btn

        reset_button = tk.Button(self.board, text="Reset Game", font=("Arial", 12), command=self.reset_game)
        reset_button.pack(pady=10)


if __name__ == "__main__":
    root1 = tk.Tk()
    game = TicTacToe(root1)
    game.main()
    root1.mainloop()