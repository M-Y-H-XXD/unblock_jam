from virtual_board import VirtualBoard
from virtual_block import VirtualBlock as vir_bk
class HandleBoardStatus:
    def __init__(self,board=None,title='virtual board'):
        self.board=board
        self.title=title
    # دالة مساعدة لإنشاء بصمة فريدة للحالة الحالية
    def get_state_signature(self, blocks_data):
        # Sort blocks deterministically by type + color + position
        normalized = []
        for block in blocks_data:
            pos = tuple(sorted(block['position']))
            normalized.append((
                block['type'],
                block['color'],
                block['orientation'].value,
                block['frozen'],
                block['numberOfMovesToUnFroze'],
                pos
            ))

        normalized.sort()  # Ensure deterministic ordering
        return str(tuple(normalized))

    def get_statuses(self,current_blocks_data,steps=0, visited=None,route=None):
        if visited is None:
            visited = set()
        if route is None:
            route = []
        if not current_blocks_data:
            return 'winning',steps,visited,route
        # print('current',current_blocks_data)
        statuses= []
        virtual_board=VirtualBoard(
            length=self.board.pixel_length,
            width=self.board.pixel_width,
            cell_size=self.board.cell_size,
            TITLE=self.title,
        )
        for gate in self.board.gates:#Shared Reference but it is ok cuz the gates are allways the same in all boards
            virtual_board.add_gate(gate)
        for dead_block in self.board.dead_blocks:#Shared Reference but it is ok cuz the dead_blocks are allways the same in all boards
            virtual_board.add_block(dead_block)

        #state_data=[v_block.get_data() for v_block in v_blocks]
        
        for data in current_blocks_data:
            
            new_virtual_block = vir_bk(
                orientation=data['orientation'],
                position=data['position'],
                color=data['color'],
                type=data['type'],
                board=virtual_board,
                movable=data['movable'],
                frozen=data['frozen'],
                numberOfMovesToUnFroze=data['numberOfMovesToUnFroze']
            )
            virtual_board.add_block(new_virtual_block)
        v_blocks=virtual_board.blocks

    
        
        block_count = len(v_blocks) 
        # print('blocks count in virtual board',block_count)
        for i in range(block_count):#for block in v_blocks:
            
            block = virtual_board.blocks[i] 
            if not block.movable: continue 
            valid_gate_up, can_up=block.can_move_up()
            if can_up:
                # virtual_board.add_state()
                block.move_up()
                route.append((block.type,'UP'))
                steps+=2
                
                
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]
                    
                    
                    state_sig = self.get_state_signature(new_state_data)
                    
                    if state_sig not in visited:
                        statuses.append(new_state_data)
                        visited.add(state_sig) 
                        
                        
                  
                    if  valid_gate_up:
                        steps-=1
                        return [new_state_data] , steps ,visited,route
                    
                    # virtual_board.undo_step()
                    block.move_down() #to restore position
                    route.append((block.type,'DOWN'))
                else:
                    steps-=1
                    #route.append('UP')
                    return 'winning',steps,visited,route
            valid_gate_down,can_down=block.can_move_down()
            if can_down:
                # virtual_board.add_state()
                block.move_down()
                route.append((block.type,'DOWN'))
                steps+=2
                
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]
                    
                    
                    state_sig = self.get_state_signature(new_state_data)
                    
                    if state_sig not in visited:
                        statuses.append(new_state_data)
                        visited.add(state_sig) 
                        
                    
                    if  valid_gate_down:
                        steps-=1
                        return [new_state_data] , steps ,visited,route
                    # virtual_board.undo_step()
                    block.move_up()
                    route.append((block.type,'UP'))
                else:
                    steps-=1
                    #route.append('DOWN')
                    return 'winning',steps,visited,route
            valid_gate_left, can_left=block.can_move_left()
            if can_left:
                # virtual_board.add_state()
                block.move_left()
                route.append((block.type,'LEFT'))
                steps+=2
                
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]
                    
                    
                    state_sig = self.get_state_signature(new_state_data)
                    
                    if state_sig not in visited:
                        statuses.append(new_state_data)
                        visited.add(state_sig) 
                        
                    
                    if  valid_gate_left:
                        steps-=1
                        return [new_state_data] , steps ,visited,route
                    # virtual_board.undo_step()
                    block.move_right()
                    route.append((block.type,'RIGHT'))
                else:
                    steps-=1
                    #route.append('LEFT')
                    return 'winning',steps,visited,route
            valid_gate_right,can_right=block.can_move_right()    
            if can_right:
                # virtual_board.add_state()
                block.move_right()
                route.append((block.type,'RIGHT'))
                steps+=2
                
                
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]
                    
                    
                    state_sig = self.get_state_signature(new_state_data)
                    
                    if state_sig not in visited:
                        statuses.append(new_state_data)
                        visited.add(state_sig) 
                        
                        
                    
                    if  valid_gate_right:
                        steps-=1
                        return [new_state_data] , steps ,visited,route
                    # virtual_board.undo_step() #it is  not necessary
                    block.move_left()
                    route.append((block.type,'LEFT'))
                else:
                    steps-=1
                    #route.append('RIGHT')
                    return 'winning',steps,visited,route
        return statuses , steps ,visited,route
        



 