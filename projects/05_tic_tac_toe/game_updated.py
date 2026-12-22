class TicTacToe:
    GRID_SIZE = 3
    EMPTY_CELL = " "

    def __init__(self) -> None:
        print("Welcome to the TIC TAC TOE game")
        self.board = [ [self.EMPTY_CELL] * self.GRID_SIZE for _ in range(self.GRID_SIZE)]
        self.counter = 0
        self.player = "X"

    def print_board(self) -> None:
        for i, r in enumerate(self.board):
            print("  |  ".join(r))
            if i < 2:
                print("---|-----|---")

    def valid_input(self, row, col) -> bool:
        in_bound = True if (0 <= row < self.GRID_SIZE) and (0 <= col < self.GRID_SIZE) else False
        return in_bound and self.board[row][col] == " "

    def user_input(self, player) -> bool:
        """
        Take user input and validate in case valid input return true in case input is invalid it return False.
        """
        self.player = "X" if self.counter % 2 == 0 else "O"
        print(f"{self.player}'S turn")
        try:
            row, col = map(int, input("Enter row and column separated by a space: ").split())
            if not self.valid_input(row, col):
                print("Invalid move: coordinates out of bounds (0-2) or cell already taken.")
                return False

            self.board[row][col] = player
            self.print_board()
            return True
        except(IndexError, ValueError):
            print("Invalid input please try again.")
            return False

    def check_wins(self, player):
        win_conditions = [
            [self.board[0][0], self.board[0][1], self.board[0][2]],
            [self.board[1][0], self.board[1][1], self.board[1][2]],
            [self.board[2][0], self.board[2][1], self.board[2][2]],
            [self.board[0][0], self.board[1][0], self.board[2][0]],
            [self.board[0][1], self.board[1][1], self.board[2][1]],
            [self.board[0][2], self.board[1][2], self.board[2][2]],
            [self.board[0][0], self.board[1][1], self.board[2][2]],
            [self.board[0][2], self.board[1][1], self.board[2][0]],
        ]
        return [player] * 3 in win_conditions

    def main(self):
        # Create board
        self.print_board()

        # User's start playing
        while self.counter <= 8:

            if self.user_input(self.player):
                # increase the counter only when there is a valid input
                self.counter += 1

            # Checking if player has won the game
            if self.counter >=5:
                if self.check_wins(self.player):
                    print(f"Player {self.player} won the match")
                    break

            # Check if game is over without result
            if self.counter == 9:
                print(f"It's a tie! ")
                break


if __name__ == "__main__":
    game = TicTacToe()
    game.main()
