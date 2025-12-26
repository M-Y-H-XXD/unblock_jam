from gate_orientation import GateOrientation
from board import Board
class Gate:

    def __init__(self,color,type,position,length=0,board=Board(),orientation=None):#orientation: 'H','V'
        
        self.type=type
        self.color=color
        self.position=position #position=(x,y) in input then it will gonna convet to [(x,y),(x,y)]

        self.length=length
        self.cell_size=board.cell_size
        self.length_of_board=board.pixel_length
        self.width_of_board=board.pixel_width
        self.orientation=orientation
        self.set_orientation()
        self.gate_cells()
    
    def set_orientation(self):
        if self.position[0]==0 or self.position[0]==self.width_of_board-self.cell_size:
            self.orientation=GateOrientation.VERTICAL
        elif self.position[1]==0 or self.position[1]==self.length_of_board-self.cell_size:
            self.orientation=GateOrientation.HORIZONTAL
    def gate_cells(self):
            start_x, start_y = self.position[0], self.position[1]
            self.position=[]
            
            if self.orientation == GateOrientation.HORIZONTAL:
                for i in range(start_x,start_x+self.length*self.cell_size,self.cell_size):             
                    self.position.append((i,start_y))
                    
            elif self.orientation == GateOrientation.VERTICAL:
            
                for i in range(start_y,start_y+self.length*self.cell_size,self.cell_size):
                     self.position.append((start_x,i))
            self.position = sorted(self.position,key=lambda x: (x[1],x[0]))

        
        
    