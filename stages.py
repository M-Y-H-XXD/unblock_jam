import json
from colors import Colors
from gate import Gate
from block import Block
from block_orientation import BlockOrientation
class Stages:
    def __init__(self):
        self.data={}
        self.shapes=[]
        self.deadBlocks=[]
        self.rows=0
        self.cols=0
        self.exits=[]
        self.colors={
            1:Colors.RED,
            2:Colors.BLUE,
            3:Colors.FUCHSIA,
            4:Colors.YELLOW,
            5:Colors.GREEN,
            6:Colors.ORANGE,
            7:Colors.LIGHTBROWN
        }
    def field(self,filePath='field-1.1.json'):
                    
        file_path = filePath

        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                
               self.data = json.load(file)
            self.rows=self.data.get('rows')
            self.cols=self.data.get('cols')
            self.deadBlocks=self.data.get('blocks')
            self.shapes=self.data.get('shapes')
            self.exits=self.data.get('exists')
            

        except FileNotFoundError:
            print(f"FileNotFoundError: {file_path}")
        except json.JSONDecodeError:
            print("JSON decoding error. Please ensure the file format is correct.")
    def specify_color(self,color):
        return self.colors.get(color)
    def add_data(self,board):
        
        for shape in self.shapes:
            color=self.specify_color(shape.get('colors'))
            coordinates=shape.get('coordinates')
            move_lock=shape.get('move_lock')
            pixel_coordinates=[]
            for coordinate in coordinates:
                temp_x=coordinate[1]*board.cell_size
                temp_y=coordinate[0]*board.cell_size
                pixel_coordinates.append((temp_x,temp_y))
            direction=shape.get('direction')
            orientation=BlockOrientation.FULL
            if direction:
                if direction=='horizontal':
                    orientation=BlockOrientation.HORIZONTAL
                elif direction=='vertical':
                    orientation=BlockOrientation.VERTICAL
            if move_lock:
                frozen=True
                block=Block(orientation, pixel_coordinates,color.value,color.name,board=board,frozen=frozen,numberOfMovesToUnFroze=move_lock)
            else:
                block=Block(orientation, pixel_coordinates,color.value,color.name,board=board)
            board.add_block(block)
        for exit in self.exits:
            color=self.specify_color(exit.get('color'))
            coordinates=exit.get('coordinates')
            coordinate=coordinates[0]
            length=len(coordinates)
            temp_x=coordinate[1]*board.cell_size
            temp_y=coordinate[0]*board.cell_size
            pixel_coordinates=(temp_x,temp_y)

            gate=Gate(color.value,color.name,pixel_coordinates,length,board=board)
            board.add_gate(gate)
        for coordinate in self.deadBlocks:
            temp_x=coordinate[1]*board.cell_size
            temp_y=coordinate[0]*board.cell_size
            pixel_coordinates=(temp_x,temp_y)
            cell=board.get_cell(pixel_coordinates)
            if not cell:
               continue
            if board.cell_on_the_corner(cell):
               continue
            if board.cell_on_the_edge(cell):
               continue
            dead_block=Block(BlockOrientation.UNMOVABLE, [pixel_coordinates],None,None,board=board,movable=False)
            board.add_block(dead_block)
