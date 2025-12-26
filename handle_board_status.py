from virtual_board import VirtualBoard
from virtual_block import VirtualBlock as vir_bk
class HandleBoardStatus:
    def __init__(self,board=None,title='virtual board'):
        self.board=board
        self.title=title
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

    def get_statuses(self,current_blocks_data,total_steps=0, visited=None,route=None):
        if visited is None:
            visited = set()
        if route is None:
            route = []
        if not current_blocks_data:
            return [(route,'winning')],total_steps,visited
        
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
        
        for i in range(block_count):#for block in v_blocks:
            
            block = virtual_board.blocks[i] 
            if not block.movable: continue 
            valid_gate_up, can_up=block.can_move_up()
            if can_up:
               
                block.move_up()
                move=(block.type,'UP')
                new_route=route+[move]
                
                total_steps+=1
                
                
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]
                    
                    
                    state_sig = self.get_state_signature(new_state_data)
                    
                    if state_sig not in visited:
                        
                        statuses.append((new_route,new_state_data))
                        visited.add(state_sig) 
                        
                        
                  
                    if  valid_gate_up:
                        
                        return [(new_route,new_state_data)] , total_steps ,visited
                    
                    
                    block.move_down() #to restore position
                    
                else:
                    
                    
                    return [(new_route,'winning')],total_steps,visited
            valid_gate_down,can_down=block.can_move_down()
            if can_down:
               
                block.move_down()
                
                move=(block.type,'DOWN')
                new_route=route+[move]
                total_steps+=1
                
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]
                    
                    
                    state_sig = self.get_state_signature(new_state_data)
                    
                    if state_sig not in visited:
                        statuses.append((new_route,new_state_data))
                        visited.add(state_sig) 
                        
                    
                    if  valid_gate_down:
                        
                        return [(new_route,new_state_data)] , total_steps ,visited
                    
                    block.move_up()
                    
                else:
                    
                    
                    return [(new_route,'winning')],total_steps,visited
            valid_gate_left, can_left=block.can_move_left()
            if can_left:
               
                block.move_left()
                move=(block.type,'LEFT')
                new_route=route+[move]
                total_steps+=1
                
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]
                    
                    
                    state_sig = self.get_state_signature(new_state_data)
                    
                    if state_sig not in visited:
                        statuses.append((new_route,new_state_data))
                        visited.add(state_sig) 
                        
                    
                    if  valid_gate_left:
                        
                        return [(new_route,new_state_data)] , total_steps ,visited
                    
                    block.move_right()
                    
                else:
                    
                   
                    return [(new_route,'winning')],total_steps,visited
            valid_gate_right,can_right=block.can_move_right()    
            if can_right:
               
                block.move_right()
                move=(block.type,'RIGHT')
                new_route=route+[move]
                
                total_steps+=1
                
                
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]
                    
                    
                    state_sig = self.get_state_signature(new_state_data)
                    
                    if state_sig not in visited:

                        statuses.append((new_route,new_state_data))
                        visited.add(state_sig) 
                        
                        
                    
                    if  valid_gate_right:
                        
                        return [(new_route,new_state_data)] , total_steps ,visited
                     
                    block.move_left()
                    
                else:
                    
                   
                    return [(new_route,'winning')],total_steps,visited
        return statuses , total_steps ,visited
    
    def get_statuses_with_cost(self,current_blocks_data, visited=None,parent_route=None,total_steps=0):
        if visited is None:
            visited = set()
        if parent_route is None:
            parent_route = []
        if not current_blocks_data:
            return [(0,'winning',parent_route)],visited,total_steps       
        statuses_with_cost= [] #[(move_cost,new_state_data) , ... ]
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

        
        
        for data in current_blocks_data:
            
            new_virtual_block = vir_bk(
                orientation=data['orientation'],
                position=data['position'],
                color=data['color'],
                type=data['type'],
                board=virtual_board,
                movable=data['movable'],
                frozen=data['frozen'],
                numberOfMovesToUnFroze=data['numberOfMovesToUnFroze'],
                #id=data['id']
            )
            virtual_board.add_block(new_virtual_block)
        v_blocks=virtual_board.blocks

    
        
        block_count = len(v_blocks) 
        
        for i in range(block_count):#for block in v_blocks:
            
            block = virtual_board.blocks[i] 
            if not block.movable: continue 
            move_cost = len(block.position)
            valid_gate_up, can_up=block.can_move_up()
            if can_up:
               
                block.move_up()
                total_steps+=1
                move=(block.type,'UP')
                new_route = parent_route + [move]
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]
                    
                    
                    state_sig = self.get_state_signature(new_state_data)
                    
                    if state_sig not in visited:
                        
                        statuses_with_cost.append((move_cost,new_state_data,new_route))
                        visited.add(state_sig) 
                        
                        if  valid_gate_up:
                        
                            return [(move_cost,new_state_data,new_route)] ,visited,total_steps
                        
                  
                    
                    
                    
                    block.move_down() #to restore position
                    
                else:
                    
                    
                    
                    return [(move_cost,'winning',new_route)],visited,total_steps
            valid_gate_down,can_down=block.can_move_down()
            if can_down:
               
                block.move_down()
                total_steps+=1
                move=(block.type,'DOWN')
                new_route = parent_route + [move]
                
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]
                    
                    
                    state_sig = self.get_state_signature(new_state_data)
                    
                    if state_sig not in visited:
                        
                        statuses_with_cost.append((move_cost,new_state_data,new_route))
                        visited.add(state_sig) 

                        if  valid_gate_down:
                        
                            return [(move_cost,new_state_data,new_route)]  ,visited,total_steps
                    
                    
                    
                    block.move_up()
                else:
                    
                    return [(move_cost,'winning',new_route)],visited,total_steps
            valid_gate_left, can_left=block.can_move_left()
            if can_left:
               
                block.move_left()
                total_steps+=1
                move=(block.type,'LEFT')
                new_route = parent_route + [move]
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]
                    
                    
                    state_sig = self.get_state_signature(new_state_data)
                    
                    if state_sig not in visited:
                        
                        statuses_with_cost.append((move_cost,new_state_data,new_route))
                        visited.add(state_sig) 
                        if  valid_gate_left:
        
                            return [(move_cost,new_state_data,new_route)] ,visited,total_steps
                    
                    
                    
                    block.move_right()
                    
                else:
    
                   
                    
                    return [(move_cost,'winning',new_route)],visited,total_steps
            valid_gate_right,can_right=block.can_move_right()    
            if can_right:
               
                block.move_right()
                total_steps+=1
                move=(block.type,'RIGHT')
                new_route = parent_route + [move]
                
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]
                    
                    
                    state_sig = self.get_state_signature(new_state_data)
                    
                    if state_sig not in visited:
                        
                        statuses_with_cost.append((move_cost,new_state_data,new_route))
                        visited.add(state_sig) 
                        if  valid_gate_right:
                        
                            return [(move_cost,new_state_data,new_route)] ,visited,total_steps
                        
                    
                    
                     
                    block.move_left()
                   
                else:
                    
                    
                    return [(move_cost,'winning',new_route)],visited,total_steps
        return statuses_with_cost ,visited,total_steps





    def get_statuses_with_heuristic(self,current_blocks_data,route=None,total_steps=0):
        
        if route is None:
            route = []
        if not current_blocks_data:
            return [(0,'winning',route)],total_steps
       
        statuses= []#(new_state_data,new_route)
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

        
        
        for data in current_blocks_data:
            
            new_virtual_block = vir_bk(
                orientation=data['orientation'],
                position=data['position'],
                color=data['color'],
                type=data['type'],
                board=virtual_board,
                movable=data['movable'],
                frozen=data['frozen'],
                numberOfMovesToUnFroze=data['numberOfMovesToUnFroze'],
                id=data['id']
            )
            virtual_board.add_block(new_virtual_block)
        v_blocks=virtual_board.blocks

    
        
        block_count = len(v_blocks) 
        for i in range(block_count):#for block in v_blocks:
            
            block = virtual_board.blocks[i] 
            if not block.movable: continue 

            target_gate=self.nearest_gate(block,virtual_board.gates)

            valid_gate_up, can_up=block.can_move_up()
            if can_up:
                
                block.move_up()
                total_steps+=1
                move=(block.type,'UP')
                
                new_route=route+[move]
               
                
                
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]
                    '''
                    H(state) =
                    A * distance(target_block → nearest_gate)
                    + B * blocking_blocks_in_path
                    + C * frozen_blocks_in_path
                    + D * dead_blocks_in_path
                   

                    where:

                        A = 1

                        B = 30

                        C = 80

                        D = 150

                        
                    '''
                    b_pos = block.position[0]#(x,y)
                    
                    influence_cells=self.influence_rectangle(block=block,gate=target_gate) # [(x,y),(x,y)]
                    blocking_blocks=0
                    frozen_blocks=0
                    dead_blocks=0
                    for cell in influence_cells:
                        for b in virtual_board.blocks:
                            if b == block:
                                continue
                            if cell in b.position:
                                blocking_blocks += 1
                                if b.frozen:
                                    frozen_blocks += 1
                        for d_b in virtual_board.dead_blocks:
                            if cell in d_b.position:
                                dead_blocks += 1

                    distance = self.manhattan_distance(b_pos, target_gate.position[0]) // self.board.cell_size

                    heuristic = (
                        distance
                        + blocking_blocks * 30
                        + frozen_blocks * 80
                        + dead_blocks * 150
                    )

                    statuses.append((heuristic,new_state_data,new_route))
                    
                    
                    if  valid_gate_up:
                        heuristic=0
                        return [(heuristic,new_state_data,new_route)],total_steps
                    
                   
                    block.move_down() #to restore position
                    
                else:
                    
                    heuristic=0
                    return [(heuristic,'winning',new_route)],total_steps
            valid_gate_down,can_down=block.can_move_down()
            if can_down:
                
                block.move_down()
                total_steps+=1
                move=(block.type,'DOWN')
                new_route=route+[move]
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]

                    b_pos = block.position[0]#(x,y)
                    
                    influence_cells=self.influence_rectangle(block=block,gate=target_gate) # [(x,y),(x,y)]
                    blocking_blocks=0
                    frozen_blocks=0
                    dead_blocks=0
                    for cell in influence_cells:
                        for b in virtual_board.blocks:
                            if b == block:
                                continue
                            if cell in b.position:
                                blocking_blocks += 1
                                if b.frozen:
                                    frozen_blocks += 1
                        for d_b in virtual_board.dead_blocks:
                            if cell in d_b.position:
                                dead_blocks += 1

                    distance = self.manhattan_distance(b_pos, target_gate.position[0]) // self.board.cell_size

                    heuristic = (
                        distance
                        + blocking_blocks * 30
                        + frozen_blocks * 80
                        + dead_blocks * 150
                    )
                    statuses.append((heuristic,new_state_data,new_route))
                    if  valid_gate_down:
                        heuristic=0
                        return [(heuristic,new_state_data,new_route)] ,total_steps
                  
                    block.move_up()
                   
                else:
                    
                    heuristic=0
                    return [(heuristic,'winning',new_route)] ,total_steps
            valid_gate_left, can_left=block.can_move_left()
            if can_left:
               
                block.move_left()
                total_steps+=1
                move=(block.type,'LEFT')
                new_route=route+[move]
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]

                    b_pos = block.position[0]#(x,y)
                        
                    influence_cells=self.influence_rectangle(block=block,gate=target_gate) # [(x,y),(x,y)]
                    blocking_blocks=0
                    frozen_blocks=0
                    dead_blocks=0
                    for cell in influence_cells:
                        for b in virtual_board.blocks:
                            if b == block:
                                continue
                            if cell in b.position:
                                blocking_blocks += 1
                                if b.frozen:
                                    frozen_blocks += 1
                        for d_b in virtual_board.dead_blocks:
                            if cell in d_b.position:
                                dead_blocks += 1

                    distance = self.manhattan_distance(b_pos, target_gate.position[0]) // self.board.cell_size

                    heuristic = (
                        distance
                        + blocking_blocks * 30
                        + frozen_blocks * 80
                        + dead_blocks * 150
                    )
                    statuses.append((heuristic,new_state_data,new_route))
                    if  valid_gate_left:
                        heuristic=0
                        return [(heuristic,new_state_data,new_route)] ,total_steps
                    
                    block.move_right()
                    
                else:
                    
                    heuristic=0
                    return [(heuristic,'winning',new_route)],total_steps
            valid_gate_right,can_right=block.can_move_right()    
            if can_right:
                
                block.move_right()
                total_steps+=1
                move=(block.type,'RIGHT')
                new_route=route+[move]
                
                
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]
                    b_pos = block.position[0]#(x,y)
                                            
                    influence_cells=self.influence_rectangle(block=block,gate=target_gate) # [(x,y),(x,y)]
                    blocking_blocks=0
                    frozen_blocks=0
                    dead_blocks=0
                    for cell in influence_cells:
                        for b in virtual_board.blocks:
                            if b == block:
                                continue
                            if cell in b.position:
                                blocking_blocks += 1
                                if b.frozen:
                                    frozen_blocks += 1
                        for d_b in virtual_board.dead_blocks:
                            if cell in d_b.position:
                                dead_blocks += 1

                    distance = self.manhattan_distance(b_pos, target_gate.position[0]) // self.board.cell_size

                    heuristic = (
                        distance
                        + blocking_blocks * 30
                        + frozen_blocks * 80
                        + dead_blocks * 150
                    )
                    statuses.append((heuristic,new_state_data,new_route))
                    if  valid_gate_right:
                        heuristic=0
                        return [(heuristic,new_state_data,new_route)] ,total_steps
                  
                    block.move_left()
                    
                else:
                    
                    heuristic=0
                    return [(heuristic,'winning',new_route)] ,total_steps
        return statuses ,total_steps
    @staticmethod
    def manhattan_distance(coordinate1,coordinate2):#(x1,y1) (x2,y2)
        dx1,dy1=coordinate1
        dx2,dy2=coordinate2
        return abs(dx1-dx2)+abs(dy1-dy2)
    @staticmethod
    def nearest_gate(block, gates):
        bx, by = block.position[0]
        best_gate = None
        best_dist = float('inf')
        for g in gates:
            if g.type==block.type:
                gx, gy = g.position[0]
                d = abs(bx - gx) + abs(by - gy)
                if d < best_dist:
                    best_dist = d
                    best_gate = g
        return best_gate #, best_dist
    
    def influence_rectangle(self,block, gate):
        bx, by = block.position[0]
        gx, gy = gate.position[0]

        min_x = min(bx, gx)
        max_x = max(bx, gx)
        min_y = min(by, gy)
        max_y = max(by, gy)

        return [
            (x, y)
            for x in range(min_x, max_x + 1, self.board.cell_size)
            for y in range(min_y, max_y + 1,  self.board.cell_size)
        ]


    def get_statuses_with_heuristic_cost(self,current_blocks_data, visited=None,parent_route=None,total_steps=0):
        if visited is None:
            visited = set()
        if parent_route is None:
            parent_route = []
        if not current_blocks_data:
            heuristic,cost=0,0
            return [(heuristic,cost,'winning',parent_route)],visited,total_steps    
        statuses_with_heuristic_cost= [] #[(move_cost,new_state_data) , ... ]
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

        
        
        for data in current_blocks_data:
            
            new_virtual_block = vir_bk(
                orientation=data['orientation'],
                position=data['position'],
                color=data['color'],
                type=data['type'],
                board=virtual_board,
                movable=data['movable'],
                frozen=data['frozen'],
                numberOfMovesToUnFroze=data['numberOfMovesToUnFroze'],
                id=data['id']
            )
            virtual_board.add_block(new_virtual_block)
        v_blocks=virtual_board.blocks

    
        
        block_count = len(v_blocks) 
        
        for i in range(block_count):#for block in v_blocks:
            
            block = virtual_board.blocks[i] 
            if not block.movable: continue 
            target_gate=self.nearest_gate(block,virtual_board.gates)
            move_cost = len(block.position)
            valid_gate_up, can_up=block.can_move_up()
            if can_up:
               
                block.move_up()
                total_steps+=1
                move=(block.type,'UP')
                new_route = parent_route + [move]
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]
                    
                    
                    state_sig = self.get_state_signature(new_state_data)
                    
                    if state_sig not in visited:
                        b_pos = block.position[0]#(x,y)
                    
                        influence_cells=self.influence_rectangle(block=block,gate=target_gate) # [(x,y),(x,y)]
                        blocking_blocks=0
                        frozen_blocks=0
                        dead_blocks=0
                        for cell in influence_cells:
                            for b in virtual_board.blocks:
                                if b == block:
                                    continue
                                if cell in b.position:
                                    blocking_blocks += 1
                                    if b.frozen:
                                        frozen_blocks += 1
                            for d_b in virtual_board.dead_blocks:
                                if cell in d_b.position:
                                    dead_blocks += 1

                        distance = self.manhattan_distance(b_pos, target_gate.position[0]) // self.board.cell_size

                        heuristic = (
                            distance
                            + blocking_blocks * 30
                            + frozen_blocks * 80
                            + dead_blocks * 150
                        )
                        statuses_with_heuristic_cost.append((heuristic,move_cost,new_state_data,new_route))
                        visited.add(state_sig) 
                        
                        if  valid_gate_up:
                            heuristic=0
                            return [(heuristic,move_cost,new_state_data,new_route)] ,visited,total_steps
                        
                  
                    
                    
                    
                    block.move_down() #to restore position
                    
                else:
                    
                    heuristic=0
                    
                    return [(heuristic,move_cost,'winning',new_route)],visited,total_steps
            valid_gate_down,can_down=block.can_move_down()
            if can_down:
               
                block.move_down()
                total_steps+=1
                move=(block.type,'DOWN')
                new_route = parent_route + [move]
                
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]
                    
                    
                    state_sig = self.get_state_signature(new_state_data)
                    
                    if state_sig not in visited:
                        b_pos = block.position[0]#(x,y)
                    
                        influence_cells=self.influence_rectangle(block=block,gate=target_gate) # [(x,y),(x,y)]
                        blocking_blocks=0
                        frozen_blocks=0
                        dead_blocks=0
                        for cell in influence_cells:
                            for b in virtual_board.blocks:
                                if b == block:
                                    continue
                                if cell in b.position:
                                    blocking_blocks += 1
                                    if b.frozen:
                                        frozen_blocks += 1
                            for d_b in virtual_board.dead_blocks:
                                if cell in d_b.position:
                                    dead_blocks += 1

                        distance = self.manhattan_distance(b_pos, target_gate.position[0]) // self.board.cell_size

                        heuristic = (
                            distance
                            + blocking_blocks * 30
                            + frozen_blocks * 80
                            + dead_blocks * 150
                        )
                        statuses_with_heuristic_cost.append((heuristic,move_cost,new_state_data,new_route))
                        visited.add(state_sig) 

                        if  valid_gate_down:
                            heuristic=0
                            return [(heuristic,move_cost,new_state_data,new_route)]  ,visited,total_steps
                    
                    
                    
                    block.move_up()
                else:
                    heuristic=0
                    return [(heuristic,move_cost,'winning',new_route)],visited,total_steps
            valid_gate_left, can_left=block.can_move_left()
            if can_left:
               
                block.move_left()
                total_steps+=1
                move=(block.type,'LEFT')
                new_route = parent_route + [move]
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]
                    
                    
                    state_sig = self.get_state_signature(new_state_data)
                    
                    if state_sig not in visited:
                        b_pos = block.position[0]#(x,y)
                    
                        influence_cells=self.influence_rectangle(block=block,gate=target_gate) # [(x,y),(x,y)]
                        blocking_blocks=0
                        frozen_blocks=0
                        dead_blocks=0
                        for cell in influence_cells:
                            for b in virtual_board.blocks:
                                if b == block:
                                    continue
                                if cell in b.position:
                                    blocking_blocks += 1
                                    if b.frozen:
                                        frozen_blocks += 1
                            for d_b in virtual_board.dead_blocks:
                                if cell in d_b.position:
                                    dead_blocks += 1

                        distance = self.manhattan_distance(b_pos, target_gate.position[0]) // self.board.cell_size

                        heuristic = (
                            distance
                            + blocking_blocks * 30
                            + frozen_blocks * 80
                            + dead_blocks * 150
                        )
                        statuses_with_heuristic_cost.append((heuristic,move_cost,new_state_data,new_route))
                        visited.add(state_sig) 
                        if  valid_gate_left:
                            heuristic=0
                            return [(heuristic,move_cost,new_state_data,new_route)] ,visited,total_steps
                    
                    
                    
                    block.move_right()
                    
                else:
    
                    heuristic=0
                    
                    return [(heuristic,move_cost,'winning',new_route)],visited,total_steps
            valid_gate_right,can_right=block.can_move_right()    
            if can_right:
               
                block.move_right()
                total_steps+=1
                move=(block.type,'RIGHT')
                new_route = parent_route + [move]
                
                if virtual_board.blocks:
                    
                    new_state_data = [b.get_data() for b in v_blocks]
                    
                    
                    state_sig = self.get_state_signature(new_state_data)
                    
                    if state_sig not in visited:
                        b_pos = block.position[0]#(x,y)
                    
                        influence_cells=self.influence_rectangle(block=block,gate=target_gate) # [(x,y),(x,y)]
                        blocking_blocks=0
                        frozen_blocks=0
                        dead_blocks=0
                        for cell in influence_cells:
                            for b in virtual_board.blocks:
                                if b == block:
                                    continue
                                if cell in b.position:
                                    blocking_blocks += 1
                                    if b.frozen:
                                        frozen_blocks += 1
                            for d_b in virtual_board.dead_blocks:
                                if cell in d_b.position:
                                    dead_blocks += 1

                        distance = self.manhattan_distance(b_pos, target_gate.position[0]) // self.board.cell_size

                        heuristic = (
                            distance
                            + blocking_blocks * 30
                            + frozen_blocks * 80
                            + dead_blocks * 150
                        )
                        statuses_with_heuristic_cost.append((heuristic,move_cost,new_state_data,new_route))
                        visited.add(state_sig) 
                        if  valid_gate_right:
                            heuristic=0
                            return [(heuristic,move_cost,new_state_data,new_route)] ,visited,total_steps
                        
                    
                    
                     
                    block.move_left()
                   
                else:
                    
                    heuristic=0
                    return [(heuristic,move_cost,'winning',new_route)],visited,total_steps
        return statuses_with_heuristic_cost ,visited,total_steps
    
    
    
    
   

    
    