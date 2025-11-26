from colors import Colors
from gate import Gate
from block import Block
from block_orientation import BlockOrientation

class TestData:
    @staticmethod
    def sample1(board):
        #to run everything correctly we need to add the coordinates from smaller to bigger from left to right and from top to bottom
        s_block=Block(BlockOrientation.FULL, [(300,300),(300,350),(300,400),(350,400)],Colors.LIGHTBROWN.value,Colors.LIGHTBROWN.name,board=board)
        board.add_block(s_block)
        ss_block=Block(BlockOrientation.FULL, [(100,100),(150,100),(200,100)],Colors.RED.value,Colors.RED.name,board=board)
        board.add_block(ss_block)
        sskblock=Block(BlockOrientation.FULL, [(100,150),(150,150)],Colors.RED.value,Colors.RED.name,board=board)
        board.add_block(sskblock)
        dead_block=Block(BlockOrientation.FULL, [(600,600),(650,600),(700,600),(700,650)],None,None,board=board,movable=False)
        board.add_block(dead_block)

        g_block=Block(BlockOrientation.HORIZONTAL, [(800,300),(850,300),(900,300),(950,300)],Colors.BLUE.value,Colors.BLUE.name,board=board)
        board.add_block(g_block)
        ggg_block=Block(BlockOrientation.VERTICAL, [(800,700),(850,700),(800,700),(850,700)],Colors.RED.value,Colors.RED.name,board=board,frozen=True,numberOfMovesToUnFroze=3)
        board.add_block(ggg_block)
        ccc_block=Block(BlockOrientation.HORIZONTAL, [(1000,500),(1050,500)],Colors.BLUE.value,Colors.BLUE.name,board=board,frozen=True,numberOfMovesToUnFroze=2)
        board.add_block(ccc_block)
        f_block=Block(BlockOrientation.FULL, [(500,500),(550,500),(600,500),(550,550)],Colors.YELLOW.value,Colors.YELLOW.name,board=board)
        board.add_block(f_block)

        o_block=Block(BlockOrientation.FULL, [(700,700),(700,750),(750,750)],Colors.GREEN.value,Colors.GREEN.name,board=board)
        board.add_block(o_block)
        ver_blo=Block(BlockOrientation.VERTICAL, [(400,400),(400,450),(450,450)],Colors.GREEN.value,Colors.GREEN.name,board=board)

        board.add_block(ver_blo)
        gate1=Gate(Colors.RED.value,Colors.RED.name,(0,500),length=2,board=board)
        board.add_gate(gate1)

        gate2=Gate(Colors.YELLOW.value,Colors.YELLOW.name,(500,0),length=3,board=board)
        board.add_gate(gate2)

        gate3=Gate(Colors.BLUE.value,Colors.BLUE.name,(1350,300),length=5,board=board)
        board.add_gate(gate3)

        gate4=Gate(Colors.GREEN.value,Colors.GREEN.name,(400,0),length=2,board=board)
        board.add_gate(gate4)

        gate5=Gate(Colors.LIGHTBROWN.value,Colors.LIGHTBROWN.name,(400,850),length=3,board=board)
        board.add_gate(gate5)

        gate6=Gate(Colors.RED.value,Colors.RED.name,(800,850),length=3,board=board)
        board.add_gate(gate6)