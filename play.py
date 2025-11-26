from board import Board
from test_data import TestData
from stages import Stages
#1400 #28 CELL
#900 #18 CELL
#CELLS =28*18=504
#cell size=50
cellSize=70
stage=Stages()
stage.field()

board=Board(
    length=cellSize*stage.rows,
    width=cellSize*stage.cols,
    cell_size=cellSize,
    TITLE="UNBLOCK JAM",
    )
stage.add_data(board)




# t=TestData()
# t.sample1(board)

if __name__ == '__main__':
    board.game_loop()

