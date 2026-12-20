class Board:
    def __init__(self):
        self.size = 3

        self.grid = [
            [" " for _ in range(self.size)] 
            for _ in range(self.size)
        ]
        pass

    def display_board(self):
        for row in self.grid:
            print(" | ".join(row))
            print("----------")
        pass

    def make_move(self, row, col, symbol):
        #check whether it's on the board
        if row < 0 or row >= self.size:
            return False

        if col < 0 or col >= self.size:
            return False


        #check whether it is occupied
        if self.grid[row][col] != " ":
            return False

        #place the symbol
        self.grid[row][col] = symbol

        return True

    def check_winner(self):

        #check rows
        for row in self.grid:
            if row[0] != " " and row[0] == row[1] == row[2]:
                return row[0]

        #check columns
        for col in range(self.size):
            if (self.grid[0][col] != " " and self.grid[0][col] == self.grid[1][col] == self.grid[2][col]):
                return self.grid[0][col]

        #check diagonals
        if ((self.grid[0][0] != " ") and
            (self.grid[0][0] == self.grid[1][1] == self.grid[2][2])):
            return self.grid[0][0]

        if((self.grid[0][2] != " ") and
           (self.grid[2][0] == self.grid[1][1] == self.grid[0][2])):
            return self.grid[2][0]

    def is_full(self):
        for row in self.grid:
            for cell in row:
                if cell == " ":
                    return False

        return True

        


board = Board()

board.make_move(0, 0, "X")
board.make_move(0, 1, "X")
board.make_move(0, 2, "X")

board.display_board()

print("Winner:", board.check_winner())