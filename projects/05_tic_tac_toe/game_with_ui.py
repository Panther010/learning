import tkinter as tk


class TicTacToe:
    def __init__(self, root: tk.Tk) -> None:
        self.board = root
        self.board.title("Tic Tac Toe")

        self.current_player = "X"
        self.counter = 0

        self.turn_label = tk.Label(self.board, text=f"{self.current_player}'s turn", font=("Arial", 18))
        self.turn_label.pack(padx=10, pady=10)

        self.status_label = tk.Label(self.board, text=f"", font=("Arial", 16))
        self.status_label.pack(pady=5)

        frame = tk.Frame(self.board)
        frame.pack()

        self.buttons = [[None] * 3 for _ in range(3)]

        for r in range(3):
            for c in range(3):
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

    def check_wins(self):
        win_conditions = [
            [self.buttons[0][0]["text"], self.buttons[0][1]["text"], self.buttons[0][2]["text"]],
            [self.buttons[1][0]["text"], self.buttons[1][1]["text"], self.buttons[1][2]["text"]],
            [self.buttons[2][0]["text"], self.buttons[2][1]["text"], self.buttons[2][2]["text"]],
            [self.buttons[0][0]["text"], self.buttons[1][0]["text"], self.buttons[2][0]["text"]],
            [self.buttons[0][1]["text"], self.buttons[1][1]["text"], self.buttons[2][1]["text"]],
            [self.buttons[0][2]["text"], self.buttons[1][2]["text"], self.buttons[2][2]["text"]],
            [self.buttons[0][0]["text"], self.buttons[1][1]["text"], self.buttons[2][2]["text"]],
            [self.buttons[0][2]["text"], self.buttons[1][1]["text"], self.buttons[2][0]["text"]],
        ]
        print(win_conditions)
        return [self.current_player] * 3 in win_conditions

    def disable_board(self):
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(state="disabled")


    def user_input(self, row, col):
        # clicked_button = self.buttons[row][col]
        # clicked_button.config(text=self.player)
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
        pass


if __name__ == "__main__":
    root1 = tk.Tk()
    game = TicTacToe(root1)
    root1.mainloop()