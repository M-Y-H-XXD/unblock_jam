from block import Block
from block_orientation import BlockOrientation
from gate_orientation import GateOrientation
class VirtualBlock(Block):
    def __init__(self,orientation,position,color,type,board,movable=True,frozen=False,numberOfMovesToUnFroze=0):
        super().__init__(orientation,position,color,type,board,movable,frozen,numberOfMovesToUnFroze)
    #def get_data(self):
    #     return super().get_data()
    # def set_data(self, data):
    #     return super().set_data(data)
    # def move(self, target_pixel_pos):
    #      return super().move(target_pixel_pos)
    # def move_horizontal(self, new_position, collision_with_gate=False, target_pixel_pos=..., old_position=None, old_top_left=None):
    #      return super().move_horizontal(new_position, collision_with_gate, target_pixel_pos, old_position, old_top_left)
    # def move_vertical(self, new_position, collision_with_gate=False, target_pixel_pos=..., old_position=None, old_top_left=None):
    #      return super().move_vertical(new_position, collision_with_gate, target_pixel_pos, old_position, old_top_left)
    # def collisionWithGate(self, old_position, old_top_left):
    #      return super().collisionWithGate(old_position, old_top_left)
    # def get_collisioning_gate(self, new_position=...):
    #      return super().get_collisioning_gate(new_position)
    # def revert_position(self, old_position, old_top_left):
    #      return super().revert_position(old_position, old_top_left)
    # def update_cells(self, old_position, new_position):
    #      return super().update_cells(old_position, new_position)
    # def move_now(self, target_pixel_pos=..., new_positions_pixel=...):
    #      return super().move_now(target_pixel_pos, new_positions_pixel)

    def move_up(self):
        dy=-self.cell_size
        current_x = self.visual_sprite.rect.x
        current_y = self.visual_sprite.rect.y
        target_x = current_x 
        target_y = current_y + dy
        self.move((target_x, target_y))                    
    def move_down(self):
        dy=self.cell_size
        current_x = self.visual_sprite.rect.x
        current_y = self.visual_sprite.rect.y
        target_x = current_x 
        target_y = current_y + dy
        self.move((target_x, target_y)) 
    def move_left(self):
        dx=-self.cell_size
        current_x = self.visual_sprite.rect.x
        current_y = self.visual_sprite.rect.y
        target_x = current_x + dx
        target_y = current_y 
        self.move((target_x, target_y)) 
    def move_right(self):
        dx=self.cell_size
        current_x = self.visual_sprite.rect.x
        current_y = self.visual_sprite.rect.y
        target_x = current_x + dx
        target_y = current_y 
        self.move((target_x, target_y)) 

    def get_collisioning_gate(self,new_position=None):
        gate=None
        if new_position:
            for gateEle in self.board.gates:
                for pos in gateEle.position:
                    if pos in new_position:#new_position.position
                        gate=gateEle
                        #print('gate found')
                        
                        break
                if gate:    
                    break
        else:
             for gateEle in self.board.gates:
                for pos in gateEle.position:
                    if pos in self.position:
                        gate=gateEle
                        # print('gate found')
                        break
                if gate:    
                    break
        if gate is None:
            print('gate not found')
            return
        return gate                




    def valid_move(self,new_position):
        if not self.movable:
            return False,False
        collision_with_gate=False
        for pos_xy in new_position: # pos_xy=(x,y)

            cell = self.board.get_cell(pos_xy)
            
            if (not cell) :
                return False,collision_with_gate
            if not self.board.cell_on_the_edge(cell):
                if cell.busy and cell.position not in self.position :
                        return False,collision_with_gate
                # else:
                #      return True,collision_with_gate

            # it can move to edge but only if there is gate there
            if self.board.cell_on_the_corner(cell):
                return False,collision_with_gate
            
            if self.board.cell_on_the_edge(cell) and not cell.gateCell:
                return False,collision_with_gate
            
            elif self.board.cell_on_the_edge(cell) and cell.gateCell:
                collision_with_gate=True
        
        return True,collision_with_gate
    def valid_collision_with_gate(self,new_position):
        gate=self.get_collisioning_gate(new_position=new_position)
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
                                
                                return True
                                
                            else:
                                return False
                        else:
                            return False
        elif gate.orientation==GateOrientation.VERTICAL:
                        yesGate=[sublist[1] for sublist in gate.position]
                        max_y_of_gate=max(yesGate)
                        min_y_of_gate=min(yesGate)
                        yesPosition=[sublist[1] for sublist in self.position]
                        max_y_of_position=max(yesPosition)
                        min_y_of_position=min(yesPosition)
                        if (min_y_of_position>=min_y_of_gate) and (max_y_of_position<=max_y_of_gate):
                            if self.type==gate.type:
                                
                                return True
                            else:   
                                return False
                        else:
                            return False   





    def can_move_up(self):
        if self.orientation==BlockOrientation.HORIZONTAL or self.frozen:
            return False,False
        dy=-self.cell_size

        new_position = [(x, y + dy) for (x, y) in self.position]
        valid,collision_with_gate=self.valid_move(new_position)
        if valid:
                    
                    if collision_with_gate:
                        
                        if self.valid_collision_with_gate(new_position):
                            return True,valid #return collision_with_gate,valid
                        else:
                            return False,False
                    return False,valid    
        else:
            return False,valid
    def can_move_down(self):
        if self.orientation==BlockOrientation.HORIZONTAL or self.frozen:
            return False,False
        dy=self.cell_size

        new_position = [(x, y + dy) for (x, y) in self.position]
        valid,collision_with_gate=self.valid_move(new_position)
        if valid:
                    if collision_with_gate:
                         if self.valid_collision_with_gate(new_position):
                             return True,valid
                         else:
                              return False,False
                    return False,valid
        else:
            return False,valid
    def can_move_left(self):
        if self.orientation==BlockOrientation.VERTICAL or self.frozen:
            return False,False
        dx=-self.cell_size

        new_position = [(x + dx, y) for (x, y) in self.position]
        valid,collision_with_gate=self.valid_move(new_position)
        if valid:
                    if collision_with_gate:
                         if self.valid_collision_with_gate(new_position):
                             return True,valid
                         else:
                              return False,False
                    return False,valid
        else:
            return False,valid
    def can_move_right(self):
        if self.orientation==BlockOrientation.VERTICAL or self.frozen:
            return False,False
        dx=self.cell_size

        new_position = [(x + dx, y) for (x, y) in self.position]
        valid,collision_with_gate=self.valid_move(new_position)
        if valid:
                   
                    if collision_with_gate:
                        
                         if self.valid_collision_with_gate(new_position):
                             return True,valid
                         else:
                              return False,False
                    return False,valid
        else:
            return False,valid
    

