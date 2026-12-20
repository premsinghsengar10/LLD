from player import Player
from board import Board
from game import Game


class TicTacToe:

    def start(self):

        player1 = Player("Prem", "X")
        player2 = Player("Rahul", "O")

        board = Board()

        game = Game(player1, player2, board)

        game.start_game()