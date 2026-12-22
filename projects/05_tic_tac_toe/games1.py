import tkinter as tk
from tkinter import messagebox


class TicTacToeUI:
    GRID_SIZE = 3
    EMPTY_CELL = " "

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.resizable(False, False)

        # Game State
        self.current_player = "X"
        self.moves = 0
        self.board: list[list[str]] = [
            [self.EMPTY_CELL] * self.GRID_SIZE for _ in range(self.GRID_SIZE)
        ]
        self.buttons: list[list[tk.Button]] = []

        self._build_ui()

    def _build_ui(self) -> None:
        """Creates the status header, 3x3 button grid, and reset button."""
        self.status_label = tk.Label(
            self.root, text=f"Player {self.current_player}'s Turn", font=("Arial", 16, "bold")
        )
        self.status_label.pack(pady=10)

        grid_frame = tk.Frame(self.root)
        grid_frame.pack(padx=10)

        for r in range(self.GRID_SIZE):
            row_buttons = []
            for c in range(self.GRID_SIZE):
                btn = tk.Button(
                    grid_frame,
                    text=self.EMPTY_CELL,
                    font=("Arial", 24, "bold"),
                    width=5,
                    height=2,
                    command=lambda row=r, col=c: self.on_cell_click(row, col),
                )
                btn.grid(row=r, column=c, padx=3, pady=3)
                row_buttons.append(btn)
            self.buttons.append(row_buttons)

        reset_btn = tk.Button(
            self.root, text="Reset Game", font=("Arial", 12), command=self.reset_game
        )
        reset_btn.pack(pady=10)

    def on_cell_click(self, row: int, col: int) -> None:
        """Handles button clicks, updates state, and checks win/tie conditions."""
        # Ignore clicks on already-occupied cells
        if self.board[row][col] != self.EMPTY_CELL:
            return

        # 1. Update internal data state and UI button
        self.board[row][col] = self.current_player
        self.buttons[row][col].config(
            text=self.current_player,
            fg="blue" if self.current_player == "X" else "red",
        )
        self.moves += 1

        # 2. Check for win
        if self.moves >= (self.GRID_SIZE * 2) - 1 and self.check_wins(self.current_player):
            messagebox.showinfo("Game Over", f"Player {self.current_player} wins!")
            self.reset_game()
            return

        # 3. Check for tie
        if self.moves == self.GRID_SIZE ** 2:
            messagebox.showinfo("Game Over", "It's a tie!")
            self.reset_game()
            return

        # 4. Switch player
        self.current_player = "O" if self.current_player == "X" else "X"
        self.status_label.config(text=f"Player {self.current_player}'s Turn")

    def check_wins(self, player: str) -> bool:
        b = self.board
        target = [player] * self.GRID_SIZE

        rows = [b[r] for r in range(self.GRID_SIZE)]
        cols = [[b[r][c] for r in range(self.GRID_SIZE)] for c in range(self.GRID_SIZE)]
        diagonals = [
            [b[i][i] for i in range(self.GRID_SIZE)],
            [b[i][self.GRID_SIZE - 1 - i] for i in range(self.GRID_SIZE)],
        ]

        return target in (rows + cols + diagonals)

    def reset_game(self) -> None:
        """Resets both the internal board state and the UI widgets."""
        self.current_player = "X"
        self.moves = 0
        self.board = [[self.EMPTY_CELL] * self.GRID_SIZE for _ in range(self.GRID_SIZE)]
        self.status_label.config(text=f"Player {self.current_player}'s Turn")

        for r in range(self.GRID_SIZE):
            for c in range(self.GRID_SIZE):
                self.buttons[r][c].config(text=self.EMPTY_CELL)


if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeUI(root)
    root.mainloop()
