
from gate_orientation import GateOrientation
from block_orientation import BlockOrientation
from board import Board
import copy
import itertools
class Block:
    #position [(x,y),(x,y)]
    counter = itertools.count()
    def __init__(self,orientation, position,color,type,board=Board(),movable=True,frozen=False,numberOfMovesToUnFroze=0):#orientation: 'H','V','full','unmovable'
        
        self.id=next(self.counter)
        self.orientation = orientation
        self.frozen=frozen
        self.numberOfMovesToUnFroze=numberOfMovesToUnFroze
        self.position = sorted(position,key=lambda x: (x[1],x[0]))#arrange the coordinates from left to right and from top to down
        self.color=color
        self.type=type
        self.movable=movable
        self.cell_size=board.cell_size
        self.length_of_board=board.pixel_length
        self.width_of_board=board.pixel_width
        self.board=board
        self.visual_sprite = None
        self.set_frozen()
    def get_data(self):
        return {
            'orientation': self.orientation,
            'position': copy.deepcopy(self.position), 
            'color': self.color,
            'type': self.type,
            'movable': self.movable,
            'frozen': self.frozen,
            'numberOfMovesToUnFroze': self.numberOfMovesToUnFroze,
            'id':self.id
        }

    
    def set_data(self, data):
        self.orientation = data['orientation']
        self.position = data['position']
        self.color = data['color'] 
        self.type = data['type']
        self.movable = data['movable']
        self.frozen = data['frozen']
        self.numberOfMovesToUnFroze = data['numberOfMovesToUnFroze']
        self.set_frozen() 
    # def __getstate__(self):
        
       
    #     state = self.__dict__.copy()
        
       
    #     state['board'] = None           
    #     state['visual_sprite'] = None   
        
    #     return state

    # def __setstate__(self, state):
       
    #     self.__dict__.update(state)
        
     
    def set_frozen(self):
        if self.frozen:
            self.movable=False
    def move(self, target_pixel_pos):
        #new_position=[(x,y),(x,y)],target_pixel_pos=(x,y)

        old_position = list(self.position) 
        old_top_left = self.visual_sprite.rect.topleft
        
        new_position = []
        dx = target_pixel_pos[0] - self.visual_sprite.rect.x
        dy = target_pixel_pos[1] - self.visual_sprite.rect.y

        new_position = [(x + dx, y + dy) for (x, y) in self.position]
      
        if not self.movable:
            return
        collision_with_gate=False
        for pos_xy in new_position: # pos_xy=(x,y)

            cell = self.board.get_cell(pos_xy)
            
            if (not cell) :
                return
            elif not self.board.cell_on_the_edge(cell):
                 if cell.busy and cell.position not in self.position:
                     return

            # it can move to edge but only if there is gate there
            elif self.board.cell_on_the_corner(cell):
                
                return
            elif not cell.gateCell:
             
                return
            elif cell.gateCell:
                collision_with_gate=True
            

        if self.orientation == BlockOrientation.FULL:
            self.move_now(target_pixel_pos=target_pixel_pos,new_positions_pixel=new_position)
            if collision_with_gate:
                self.collisionWithGate(old_position,old_top_left)
            self.board.add_state()

        elif self.orientation == BlockOrientation.VERTICAL:
            self.move_vertical(new_position,collision_with_gate,target_pixel_pos=target_pixel_pos,old_top_left=old_top_left,old_position=old_position)
            self.board.add_state()
        elif self.orientation == BlockOrientation.HORIZONTAL:
            self.move_horizontal(new_position,collision_with_gate,target_pixel_pos=target_pixel_pos,old_top_left=old_top_left,old_position=old_position)
            self.board.add_state()
        
    def move_vertical(self,new_position,collision_with_gate=False,target_pixel_pos=(),old_position=None,old_top_left=None):
            
            for new_pos_xy ,pos_xy in zip(new_position,self.position): # new_pos_xy=(x,y)  # pos_xy=(x,y)
                    if new_pos_xy[0]!=pos_xy[0]:
                    
                     return

            self.move_now(target_pixel_pos=target_pixel_pos,new_positions_pixel=new_position)
            if collision_with_gate:
                self.collisionWithGate(old_position,old_top_left)#

    def move_horizontal(self,new_position,collision_with_gate=False,target_pixel_pos=(),old_position=None,old_top_left=None):

            for new_pos_xy ,pos_xy in zip(new_position,self.position): # new_pos_xy=(x,y)  # pos_xy=(x,y)
                    if new_pos_xy[1]!=pos_xy[1]:
 
                        return
   
            self.move_now(new_positions_pixel=new_position,target_pixel_pos=target_pixel_pos)         
            if collision_with_gate:
                self.collisionWithGate(old_position,old_top_left)

    def collisionWithGate(self,old_position,old_top_left):


                    gate=self.get_collisioning_gate()
                    if gate:
                        #handling the case when the block is not collisioning with two gates at the same time and also checking if the block is completely inside the gate area  
                        if gate.orientation==GateOrientation.HORIZONTAL:
                            xesGate=[sublist[0] for sublist in gate.position]# xesGate: all x coordinates of gate
                            max_x_of_gate=max(xesGate)
                            min_x_of_gate=min(xesGate)
                            xesPosition=[sublist[0] for sublist in self.position]
                            max_x_of_position=max(xesPosition)
                            min_x_of_position=min(xesPosition)
                            if (min_x_of_position>=min_x_of_gate) and (max_x_of_position<=max_x_of_gate):
                                if self.type==gate.type:
                                    self.board.collision(block=self,gate=gate)
                                else:
                                    self.revert_position(old_position, old_top_left)
                                    return
                            else:
                                self.revert_position(old_position, old_top_left)
                                return
                        elif gate.orientation==GateOrientation.VERTICAL:
                            yesGate=[sublist[1] for sublist in gate.position]
                            max_y_of_gate=max(yesGate)
                            min_y_of_gate=min(yesGate)
                            yesPosition=[sublist[1] for sublist in self.position]
                            max_y_of_position=max(yesPosition)
                            min_y_of_position=min(yesPosition)
                            if (min_y_of_position>=min_y_of_gate) and (max_y_of_position<=max_y_of_gate):
                                if self.type==gate.type:
                                    self.board.collision(block=self,gate=gate)
                                else:
                                    self.revert_position(old_position, old_top_left)
                                    return
                            else:
                                self.revert_position(old_position, old_top_left)
                                return
                    else:
                        self.revert_position(old_position, old_top_left)
                        return
    def get_collisioning_gate(self):
                  #srarching for the gate which the block is on it 
                    
                    gate=None
                    for gateEle in self.board.gates:
                        for pos in gateEle.position:
                            if pos in self.position:
                                gate=gateEle
                                print('gate found')
                                
                                break
                        if gate:
                            break
                    if gate is None:
                        print('gate not found')
                        return
                    return gate


    def revert_position(self, old_position, old_top_left):
        
        self.update_cells(self.position,old_position)
        self.position = old_position
        if self.visual_sprite:
            self.visual_sprite.rect.topleft = old_top_left



    #free for old cells and busy for new one
    def update_cells(self, old_position, new_position):

        for pos in old_position:
            cell = self.board.get_cell(pos)
            if cell and not cell.gateCell:
                cell.set_free()
        
        for pos in new_position:
            cell = self.board.get_cell(pos)
            if cell:
                cell.set_busy()
    def move_now(self,target_pixel_pos=(),new_positions_pixel=[]):

            self.update_cells(self.position,new_positions_pixel)
            self.position = new_positions_pixel
            
          
            self.visual_sprite.rect.x = target_pixel_pos[0]
            self.visual_sprite.rect.y = target_pixel_pos[1]
            

             
                          
    def valid_vertical_move(self,new_position):
         for new_pos_xy ,pos_xy in zip(new_position,self.position): # new_pos_xy=(x,y)  # pos_xy=(x,y)
                    if new_pos_xy[0]!=pos_xy[0]:
                    
                     return False
         return True
    def valid_horizontal_move(self,new_position):
         for new_pos_xy ,pos_xy in zip(new_position,self.position): # new_pos_xy=(x,y)  # pos_xy=(x,y)
                    if new_pos_xy[1]!=pos_xy[1]:
 
                        return False
         return True
   







