import tkinter as tk
from tkinter import messagebox


class TicTacToe:

    def tic_tac_toe_board(self) -> list:
        return [[" "] * 3 for _ in range(3)]

    def print_board(self, game_board) -> None:
        # Updates the button text to match your 2D list 'board'
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(text=game_board[r][c])

    def user_input(self, row, col) -> None:
        # Determine current player using your exact counter logic
        player = "X" if self.counter % 2 == 0 else "O"

        # Your exact validation & board update logic
        if self.board[row][col] == " ":
            self.board[row][col] = player
            self.print_board(self.board)
            self.counter += 1
        else:
            messagebox.showwarning("Invalid Move", "Place already taken.")
            return

        # Your exact win & tie checks
        if self.counter >= 5:
            if self.check_wins(self.board, player):
                messagebox.showinfo("Game Over", f"Player {player} won the match")
                self.root.destroy()
                return

        if self.counter == 9:
            messagebox.showinfo("Game Over", "It's a tie!")
            self.root.destroy()
            return

        # Update turn label for next player
        next_player = "X" if self.counter % 2 == 0 else "O"
        self.turn_label.config(text=f"{next_player}'S turn")

    def check_wins(self, board, player):
        win_conditions = [
            [board[0][0], board[0][1], board[0][2]],
            [board[1][0], board[1][1], board[1][2]],
            [board[2][0], board[2][1], board[2][2]],
            [board[0][0], board[1][0], board[2][0]],
            [board[0][1], board[1][1], board[2][1]],
            [board[0][2], board[1][2], board[2][2]],
            [board[0][0], board[1][1], board[2][2]],
            [board[0][2], board[1][1], board[2][0]],
        ]
        return [player] * 3 in win_conditions

    def main(self):
        # Create board & counter just like your original main()
        self.board = self.tic_tac_toe_board()
        self.counter = 0

        # Setup Tkinter window
        self.root = tk.Tk()
        self.root.title("TIC TAC TOE")

        self.turn_label = tk.Label(self.root, text="X'S turn", font=("Arial", 16))
        self.turn_label.pack(pady=10)

        frame = tk.Frame(self.root)
        frame.pack()

        # Create 3x3 grid of buttons linked to your user_input method
        self.buttons = [[None] * 3 for _ in range(3)]
        for r in range(3):
            for c in range(3):
                btn = tk.Button(
                    frame,
                    text=" ",
                    font=("Arial", 24),
                    width=5,
                    height=2,
                    command=lambda row=r, col=c: self.user_input(row, col),
                )
                btn.grid(row=r, column=c)
                self.buttons[r][c] = btn

        self.print_board(self.board)
        self.root.mainloop()


if __name__ == "__main__":
    game = TicTacToe()
    game.main()
