from Entity.cell import Cell

class Board():
    def __init__(self, size):
        self._board_size = size
        self._cells = []
        self.populate_board()

    def populate_board(self):
        for i in range(0, self._board_size):
            self._cells.append(Cell(i))
