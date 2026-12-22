class TicTacToe:

    def tic_tac_toe_board(self) -> list:
        print("Welcome to the TIC TAC TOE game")
        return [ [" "] * 3 for _ in range(3)]

    def print_board(self, game_board) -> None:
        for i, r in enumerate(game_board):
            print("  |  ".join(r))
            if i < 2:
                print("---|-----|---")

    def user_input(self, board, player) -> bool:
        """
        Take user input and validate in case valid input return true in case input is invalid it return False.
        """
        row, col = map(int, input("Enter row and column separated by a space: ").split())
        try:
            if board[row][col] == " ":
                board[row][col] = player
                self.print_board(board)
                return True
            else:
                print("Place already taken. ")
        except(IndexError, ValueError):
            print("Invalid input please try again. give value between 0, 2")

        return False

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
        # Create board
        board = self.tic_tac_toe_board()
        self.print_board(board)
        counter = 0

        # User's start playing
        while counter <= 8:
            player = "X" if counter % 2 == 0 else "O"
            print(f"{player}'S turn")
            if self.user_input(board, player):
                # increase the counter only when there is a valid input
                counter += 1

            # Checking if player has won the game
            if counter >=5:
                if self.check_wins(board, player):
                    print(f"Player {player} won the match")
                    break

            if counter == 9:
                print(f"It's a tie! ")
                break


if __name__ == "__main__":
    game = TicTacToe()
    game.main()
