import tkinter as tk


class TicTacToe:
    def __init__(self, root: tk.Tk) -> None:
        self.board = root
        self.board.title("Tic Tac Toe")

        self.turn_label = tk.Label(self.board, text="X's turn", font=("Arial", 18))
        self.turn_label.pack(padx=10, pady=10)

        self.player = "X"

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

    def user_input(self, row, col):
        clicked_button = self.buttons[row][col]
        clicked_button.config(text=self.player)

    def main(self):
        pass


if __name__ == "__main__":
    root1 = tk.Tk()
    game = TicTacToe(root1)
    root1.mainloop()