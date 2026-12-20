from board import Board

class Game: 
    def __init__(self,player1,player2, board):
        self.players = [player1,player2]
        self.board = board
        self.current_player_index = 0
        pass

    def get_current_player(self):
        return self.players[self.current_player_index]

    def switch_turn(self):
        self.current_player_index  = 1 - self.current_player_index

    def start_game(self):

        print("Welcome to Tic Tac Toe!")

        while True:

            # Display current board
            self.board.display_board()

            # Get current player
            player = self.get_current_player()

            print(f"{player.name}'s turn ({player.symbol})")

            # Get user input
            try:
                row = int(input("Enter row (0-2): "))
                col = int(input("Enter column (0-2): "))

            except ValueError:
                print("Please enter valid numbers.")
                continue

            # Validate and make move
            valid_move = self.board.make_move(
                row, col, player.symbol
            )

            if not valid_move:
                print("Invalid move! Try again.")
                continue

            # Check winner
            winner = self.board.check_winner()

            if winner:
                self.board.display_board()
                print(f"Congratulations! {player.name} wins!")
                break

            # Check draw
            if self.board.is_full():
                self.board.display_board()
                print("Game ended in a draw!")
                break

            # Switch player
            self.switch_turn()

