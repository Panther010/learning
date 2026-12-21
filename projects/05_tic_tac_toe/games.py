from shared.logger import get_logger


class TicTacToe:
    logger = get_logger(__name__)

    def tic_tac_toe_board(self) -> list:
        print("Welcome to the TIC TAC TOE game")
        return [ [" "] * 3 for _ in range(3)]

    def print_board(self, game_board):
        print(game_board)
        for r in game_board:
            print("  |  ".join(r))
            print("---|-----|---")

    def user_input(self, board, player):
        row = int(input("Please enter the row number: "))
        col = int(input("Please enter the row number: "))
        board[row][col] = player

        self.print_board(board)

    def check_wins(self, board):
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
        print(win_conditions)
        pass

    def main(self):
        board = self.tic_tac_toe_board()
        self.print_board(board)
        # run below logic in while loop ne time enter X and one time enter O
        # Check user inputs are valid
        # Check victory
        # Come out of loop
        counter = 0
        while True:
            player = "X" if counter % 2 == 0 else "O"
            self.user_input(board, player)
            counter += 1

            if counter >=5:
                self.check_wins(board)


if __name__ == "__main__":
    game = TicTacToe()
    game.main()
