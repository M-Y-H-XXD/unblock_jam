import queue
from cell import Cell
import sys
import pygame
from pygame.sprite import Group
from colors import Colors
from composite_cell import CompositeCell
from gate_orientation import GateOrientation
from side_bar import Sidebar
from game_state import GameState
from block_orientation import BlockOrientation
from datetime import datetime,timedelta
import threading
class Board:
    def __init__(self,length=100,width=100,cell_size=10,TITLE='UnTitled',grid_color=Colors.BLACK.value,fps=60,edge_color=Colors.BROWN2.value,background_color=Colors.BROWN.value,frame_color=Colors.WHITE.value,sidebar_color=Colors.GRAY.value):#length: y axis , width: x axis
        self.length=length/cell_size # y axis
        self.width=width/cell_size # x axis
        self.pixel_length=length
        self.pixel_width=width
        self.cell_size=cell_size
        self.cols = self.width // self.cell_size
        self.rows = self.length // self.cell_size
        self.sideBarWidth =2*self.pixel_width//3
        self.sideBarHeight=self.pixel_length
        self.totalWidth = self.pixel_width + self.sideBarWidth
        self.totalHeight = self.pixel_length 
        self.grid_color=grid_color
        self.fps=fps
        self.edge_color=edge_color
        self.background_color=background_color
        self.title=TITLE
        self.screen,self.clock,self.gameSurface,self.sidebarSurface=self.init_board(TITLE)
        self.sidebar_color=sidebar_color
        self.all_sprites = Group()#for dead blocks & gates
        self.block_sprites=Group()
        self.blocks=[]
        self.dead_blocks=[]
        self.gates=[]
        self.cells=[]
        self.frame_color=frame_color
        self.active_block_index = -1 
        self.active_block = None
        self.sidebar_button_rects={}
        self.blocks_states=[]
        self.state_index=-1
        self.game_state = GameState.RUNNING 
        self.victory_button_rects = {}
        self.create_cells()

    def create_cells(self):
        for y in range(0, self.pixel_length, self.cell_size): 
            for x in range(0, self.pixel_width, self.cell_size): 
                
                new_cell = Cell(x, y) 
                self.cells.append(new_cell)
    def cell_on_the_corner(self,cell):
        if cell.position==(0,0) or cell.position==(self.pixel_width-self.cell_size,0) or cell.position==(self.pixel_width-self.cell_size,self.pixel_length-self.cell_size) or cell.position==(0,self.pixel_length-self.cell_size):
            return True
        return False
    def cell_on_the_edge(self,cell):
        if  cell.position[0]==0 or cell.position[0]==self.pixel_width-self.cell_size or cell.position[1]==0 or cell.position[1]==self.pixel_length-self.cell_size:
            return True
        return False
    
    # if one of the blocks of block is out of the board or it is on edge or it is on corner then i will not gonna add that block
    def add_block(self,block):
        
        for pos in block.position:
            cell = self.get_cell(pos)
            
            if not cell:
               print('there is a block out of the board')
               return
            if self.cell_on_the_corner(cell):
               print('there is a block on the corner')
               return
            if self.cell_on_the_edge(cell):
               print('there is a block on the edge')
               return
            
            
        for pos in block.position:
            cell = self.get_cell(pos)
            if cell:
                cell.set_busy()

        if block.orientation==BlockOrientation.UNMOVABLE:#then it is dead block
                self.add_unmovable_block_in_the_middle_of_the_board(block)
                return
        

        composite_cell=CompositeCell(block.color, [( (pos[0]-block.position[0][0])//self.cell_size , (pos[1]-block.position[0][1])//self.cell_size ) for pos in block.position],self.cell_size,block.position[0][0],block.position[0][1],movable=block.movable,block_logic=block)
        
        self.blocks.append(block)
        block.visual_sprite = composite_cell 
        self.block_sprites.add(composite_cell)
        if self.active_block is None and block.movable:
            self.active_block = block
            self.active_block_index = len(self.blocks) - 1
        
    def add_unmovable_block_in_the_middle_of_the_board(self,block):
        self.dead_blocks.append(block)
        composite_cell=CompositeCell(self.edge_color, [( (pos[0]-block.position[0][0])//self.cell_size , (pos[1]-block.position[0][1])//self.cell_size ) for pos in block.position],self.cell_size,block.position[0][0],block.position[0][1],movable=block.movable,block_logic=block)
        block.visual_sprite = composite_cell 
        self.all_sprites.add(composite_cell)
        
    def add_unmovable_block(self,cell):
            cell = self.get_cell(cell.position)
            if cell:
                cell.set_busy()
                self.all_sprites.add(CompositeCell(self.edge_color, [(0,0)],self.cell_size,cell.position[0],cell.position[1],movable=False))


    def remove_block(self,block):
        for pos in block.position:
            cell = self.get_cell(pos)
            if cell and not cell.gateCell:
                cell.set_free()
        self.blocks.remove(block)
        self.block_sprites.remove(block.visual_sprite)
        self.broke_one_ice_for_frozen_blocks()
        if self.active_block == block:
            self.active_block = None 
            self.switch_active_block() 
        print('block removed successfully')
        self.winning_the_game()
    # if one of the blocks of gate is out of the board or it is on the corner or it is  not onw the  edge of the board then i will not gonna add this block
    def add_gate(self,gate):
      
            cells_of_gate=[]

            for pos in gate.position:
                cell = self.get_cell(pos)
                
                if not cell:
                    print('there is a block of gate out of the board')
                    return
                if self.cell_on_the_corner(cell):
                    print('a block of gate is on the corner')
                    return
                if not self.cell_on_the_edge(cell):
                    print('a block of gate is not on the edge')
                    return
                
            temp=0
            for pos in gate.position:
                cell = self.get_cell(pos)
                if cell:
                    cell.set_busy()
                    cell.set_gate_cell()
                    if gate.orientation==GateOrientation.VERTICAL:
                        cells_of_gate.append((0,temp))
                    elif gate.orientation==GateOrientation.HORIZONTAL:
                        cells_of_gate.append((temp,0))
                    temp+=1
            self.gates.append(gate)
             
            self.all_sprites.add(CompositeCell(gate.color, cells_of_gate,self.cell_size,gate.position[0][0],gate.position[0][1],movable=False))
                      


        
    def collision(self,block=None,gate=None):
        if block and block.type==gate.type:
            if block in self.blocks:
                self.remove_block(block)
            else:
                print('block not found')
    def get_cell(self,position): #position=(x,y)
        for cell in self.cells:
            if cell.position==position:
                return cell
        return None

    #first i add gates the i make all the edge with a unmovable block     
    #putting unmovable blocks in edges after adding gates

    def build_edges(self):
        if self.gates==[]:
             return
        for i in range(len(self.cells)):
            cell = self.cells[i]
            horizontal_edge=(cell.position[1]==0 or cell.position[1]==self.pixel_length-self.cell_size)
            vertical_edge=(cell.position[0]==0 or cell.position[0]==self.pixel_width-self.cell_size)
            if horizontal_edge or vertical_edge:
                if not cell.busy:
                    cell.set_busy()
                    self.add_unmovable_block(cell)
            

    def init_board(self,TITLE):     
                           
        pygame.init() 
        screen = pygame.display.set_mode((self.totalWidth, self.totalHeight))
        gameSurface = screen.subsurface(
            (0, 0, self.pixel_width, self.pixel_length)
        )
        
        
        sidebarSurface = screen.subsurface(
            (self.pixel_width, 0, self.sideBarWidth, self.pixel_length)
        )
        pygame.display.set_caption(TITLE)
        clock = pygame.time.Clock()
        return screen,clock,gameSurface,sidebarSurface


    def draw_grid(self,color=Colors.BLACK.value):
        for x in range(0, self.pixel_width, self.cell_size):
            pygame.draw.line(self.gameSurface, color, (x, 0), (x, self.pixel_length))
        for y in range(0, self.pixel_length, self.cell_size):
            pygame.draw.line(self.gameSurface, color, (0, y), (self.pixel_width, y))
    def broke_one_ice_for_frozen_blocks(self):
        for block in self.blocks:
            if block.frozen and not block.movable:
                for sprt in self.block_sprites:
                        if sprt.start_x==block.position[0][0] and sprt.start_y==block.position[0][1]:
                            sprite=sprt
                            break
                block.numberOfMovesToUnFroze-=1
                if block.numberOfMovesToUnFroze < 0:
                    block.numberOfMovesToUnFroze = 0
                sprite.update_visual_state(block.frozen,block.numberOfMovesToUnFroze)
                if block.numberOfMovesToUnFroze==0:
                    block.frozen = False
                    block.movable=True
                    sprite.update_visual_state(False,0)
                    sprite.movable=True
    

    def switch_active_block(self):
        
        movable_blocks = [b for b in self.blocks if b.movable]

        if not movable_blocks:
            self.active_block = None
            self.active_block_index = -1
            return

       
        try:
            current_index_in_movable = movable_blocks.index(self.active_block)
        except ValueError:
            current_index_in_movable = -1
        
        
        next_index = (current_index_in_movable + 1) % len(movable_blocks)
        
        
        self.active_block = movable_blocks[next_index]
        
        self.active_block_index = self.blocks.index(self.active_block)

    def draw_sidebar(self):
        sidebar=Sidebar(
            self.sidebarSurface,
            self.sideBarHeight,
            self.sideBarWidth,
            self.sidebar_color,
            board=self
            )
        sidebar.create_sidebar()
    def game_loop(self):
        running = True
        self.add_state()
        while running:
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    
                    mouse_x, mouse_y = event.pos
                    if self.game_state == GameState.WON:
                        
                        if self.victory_button_rects.get('retry') and self.victory_button_rects['retry'].collidepoint(mouse_x, mouse_y):
                            self.returning_to_initial_state()
                        elif self.victory_button_rects.get('quit') and self.victory_button_rects['quit'].collidepoint(mouse_x, mouse_y):
                            running = False
                    elif self.game_state == GameState.RUNNING:
                        sidebar_start_x = self.pixel_width 
                        
                    
                        if mouse_x >= sidebar_start_x and mouse_x < self.totalWidth:
                            
                            #buttons start from 0 so we should sidebar_x = mouse_x - sidebar_start_x
                            sidebar_x = mouse_x - sidebar_start_x
                            sidebar_y = mouse_y
                            
                        
                            retry_rect = self.sidebar_button_rects.get('retry')
                            undo_rect = self.sidebar_button_rects.get('undo')
                            solving_dfs_rect = self.sidebar_button_rects.get('solving_dfs')
                            solving_recursive_dfs_rect = self.sidebar_button_rects.get('solving_recursive_dfs')
                            solving_bfs_rect = self.sidebar_button_rects.get('solving_bfs')
                            if retry_rect and retry_rect.collidepoint(sidebar_x, sidebar_y):
                                self.returning_to_initial_state()
                                
                            
                            elif undo_rect and undo_rect.collidepoint(sidebar_x, sidebar_y):
                                self.undo_step()
                            
                            
                            elif solving_dfs_rect and solving_dfs_rect.collidepoint(sidebar_x, sidebar_y):
                                # self.solving_by_dfs()
                                self.start_dfs_bot()
                            elif solving_recursive_dfs_rect and solving_recursive_dfs_rect.collidepoint(sidebar_x, sidebar_y):
                                #self.solving_by_recursive_dfs()
                                self.start_recursive_dfs_bot()
                            elif solving_bfs_rect and solving_bfs_rect.collidepoint(sidebar_x, sidebar_y):
                                #self.solving_by_bfs()
                                self.start_bfs_bot()

                           
                
                if event.type == pygame.KEYDOWN:
                    
                    if event.key == pygame.K_TAB:
                        self.switch_active_block()
                        continue
                        
                    if self.active_block and self.active_block.movable:
                        
                        block_to_move = self.active_block
                        cell_size = self.cell_size
                        
                        dx, dy = 0, 0
                        
                        if event.key == pygame.K_w: # Up 
                            dy = -cell_size
                        elif event.key == pygame.K_s: # Down 
                            dy = cell_size
                        elif event.key == pygame.K_a: # Left 
                            dx = -cell_size
                        elif event.key == pygame.K_d: # Right 
                            dx = cell_size
                        
                        # if there is an actual move 
                        if dx != 0 or dy != 0:

                            
                            current_x = block_to_move.visual_sprite.rect.x
                            current_y = block_to_move.visual_sprite.rect.y
                            target_x = current_x + dx
                            target_y = current_y + dy

                         
                            block_to_move.move((target_x, target_y))

       

           
            self.gameSurface.fill(self.background_color)
            
           
            if self.active_block and self.active_block.visual_sprite:
               
                active_rect = self.active_block.visual_sprite.rect.inflate(6, 6)
                pygame.draw.rect(self.gameSurface, self.frame_color, active_rect, 3) 
            if self.game_state == GameState.RUNNING:
                self.build_edges()
                self.all_sprites.draw(self.gameSurface)
                self.block_sprites.draw(self.gameSurface)
                self.draw_grid(self.grid_color) 
                self.draw_sidebar()
            elif self.game_state == GameState.WON:
                self.draw_victory_screen()    
            pygame.display.flip()
            self.clock.tick(self.fps)    
        pygame.quit()
        sys.exit()
    
    def add_state(self):
        
        current_state_data = [block.get_data() for block in self.blocks]
        
        
        if self.state_index < len(self.blocks_states) - 1:
            del self.blocks_states[self.state_index+1:]
            
        self.blocks_states.append(current_state_data)
        self.state_index += 1   
        
    def returning_to_initial_state(self):
       
        if not self.blocks_states:
            return

        print('Retry')
        self.game_state = GameState.RUNNING
        
        
        self.state_index = 0
        
        
        initial_state_data = self.blocks_states[0]
        
      
        self.blocks_states = [initial_state_data]
        
        
        self.restore_board_state(initial_state_data)
    
    def undo_step(self):
        if self.state_index > 0:
            self.state_index -= 1
            previous_state_data = self.blocks_states[self.state_index]
            self.restore_board_state(previous_state_data)
            print('undo step executed')
        else:
            print('nothing to undo')
    def restore_board_state(self, state_data):
       
        for block in self.blocks:
            self.update_cells(block.position, [], free_only=True)
        self.full_rebuild(state_data)
        for block in self.blocks:
            self.update_cells([], block.position, busy_only=True)
            
        
        if self.active_block not in self.blocks or not self.active_block.movable:
             self.switch_active_block()
    def update_cells(self, old_pos, new_pos, free_only=False, busy_only=False):
        if not busy_only:
            for pos in old_pos:
                cell = self.get_cell(pos)
                if cell and not cell.gateCell:
                    cell.set_free()
        
        if not free_only:
            for pos in new_pos:
                cell = self.get_cell(pos)
                if cell:
                    cell.set_busy()

    
    def full_rebuild(self, state_data):
        from block import Block
        for block in self.blocks:
            if block.visual_sprite:
                block.visual_sprite.kill()
        self.blocks.clear()
        
       
        for data in state_data:
            
            new_block = Block(
                orientation=data['orientation'],
                position=data['position'],
                color=data['color'],
                type=data['type'],
                board=self,
                movable=data['movable'],
                frozen=data['frozen'],
                numberOfMovesToUnFroze=data['numberOfMovesToUnFroze']
            )
            self.add_block(new_block) 

    def winning_the_game(self):
        if self.blocks==[]:
            self.game_state=GameState.WON
            
    def draw_victory_screen(self):    
        overlay = pygame.Surface((self.totalWidth, self.totalHeight))
        overlay.fill(self.sidebar_color) 
        self.screen.blit(overlay, (0, 0))
        big_font=self.totalWidth//17
        small_font=self.totalWidth//35
        
        font_title = pygame.font.Font(None, int(big_font))
        font_button = pygame.font.Font(None, int(small_font))
        
        
        victory_text = font_title.render("VICTORY!", True, Colors.YELLOW.value)
        text_rect = victory_text.get_rect(center=(self.totalWidth // 2, self.totalHeight // 3))
        self.screen.blit(victory_text, text_rect)
        
        #BUTTON LOCATION
        button_width = self.totalWidth//7
        button_height = self.totalHeight//18
        gap = self.totalWidth//35
        start_y = self.totalHeight // 2

        
        retry_rect = pygame.Rect(
            (self.totalWidth // 2) - button_width - (gap // 2), 
            start_y, 
            button_width, 
            button_height
        )
       
        quit_rect = pygame.Rect(
            (self.totalWidth // 2) + (gap // 2), 
            start_y, 
            button_width, 
            button_height
        )
        
        
        
       
        pygame.draw.rect(self.screen, Colors.LIGHTGREEN.value, retry_rect, 0, border_radius=20)
        retry_label = font_button.render("RETRY", True, Colors.WHITE.value)
        self.screen.blit(retry_label, retry_label.get_rect(center=retry_rect.center))
        
        
        pygame.draw.rect(self.screen, Colors.LIGHTRED.value, quit_rect, 0, border_radius=20)
        quit_label = font_button.render("QUIT", True, Colors.WHITE.value)
        self.screen.blit(quit_label, quit_label.get_rect(center=quit_rect.center))
        
        self.victory_button_rects = {
            'retry': retry_rect,
            'quit': quit_rect
        }
    @staticmethod
    def diff_time(start, end):
        time_difference = end - start
        total_seconds = time_difference.total_seconds()
        clean_seconds = int(total_seconds)
        clean_timedelta = timedelta(seconds=clean_seconds)
        return clean_timedelta
    def algorithm_solved(self,label='',start_time=0,end_time=0,steps=0,cases=0,route=[]):
        print(f'{label}: ', self.diff_time(start_time, end_time))
        print('solved in: ',steps,' steps')
        print('cases checked: ',cases)
        print('route length: ',len(route))
        #print('route: ',route)
    # def is_state_equal(self):
    #     pass
    
    
    

    def start_dfs_bot(self):
        bot_thread = threading.Thread(
            target=self.solving_by_dfs,   
            daemon=True                    # ينتهي هذا الثريد تلقائياً عند غلق البرنامج
        )
        bot_thread.start()
    @staticmethod
    def stop_bot():
        print("Stopping the bot.")
        sys.exit(0)
    def solving_by_dfs(self):
        from handle_board_status import HandleBoardStatus

        handler=HandleBoardStatus(board=self,title='DFS ALGORITHM')
        initial_data = [b.get_data() for b in self.blocks]
        initial_sig = handler.get_state_signature(initial_data)
        visited = {initial_sig} 
        steps=0
        route=[]
        start_time = datetime.now()
                
        stoping_time = timedelta(seconds=300)

        
        future_time = start_time + stoping_time
        print("Starting DFS...")
        statuses, steps,visited,route = handler.get_statuses(initial_data,steps=steps,visited=visited,route=route)
        if statuses==[] and self.blocks:
            print('no possible moves')
            return
        if statuses=='winning':
            print('Winning immediately!')
            return
        
        
        while statuses:
            if datetime.now() >= future_time:
                print("Time limit reached. Stopping the bot.")
                self.stop_bot()
            status=statuses.pop(-1)
            if status:
                sts,steps,visited,route =handler.get_statuses(status,steps=steps,visited=visited,route=route)
                if sts=='winning':
                    self.algorithm_solved(
                        label='DFS solving time',
                        start_time=start_time,
                        end_time=datetime.now(),
                        steps=steps,
                        cases=len(visited),
                        route=route
                        )
                    return
                statuses.extend(sts)
      
    def start_recursive_dfs_bot(self):
        bot_thread = threading.Thread(
            target=self.solving_by_recursive_dfs,   
            daemon=True                    # ينتهي هذا الثريد تلقائياً عند غلق البرنامج
        )
        bot_thread.start()
    def recursive_solving(self,handler,start_time,future_time,statuses,visited,route,call_limit,steps=0,call=0):
        call+=1
        if call>=call_limit-50:
            print('max recursive calls reached')
            return
        # print('call=',call)
        # print('call limit=',call_limit)
        if datetime.now() >= future_time:
            print("Time limit reached. Stopping the bot.")
            self.stop_bot()
        if statuses==[]:
            return
        status=statuses.pop(-1)

        if status:
                sts,steps,visited,route =handler.get_statuses(status,steps=steps,visited=visited,route=route)
                if sts=='winning':
                    print('recursive calls: ',call)
                    self.algorithm_solved(
                        label='RECURSIE DFS solving time',
                        start_time=start_time,
                        end_time=datetime.now(),
                        steps=steps,
                        cases=len(visited),
                        route=route
                        )
                    return
                statuses.extend(sts)
       
        self.recursive_solving(handler,start_time,future_time ,statuses=statuses,visited=visited,route=route,call_limit=call_limit,steps=steps,call=call)
    def solving_by_recursive_dfs(self):
        from handle_board_status import HandleBoardStatus

        handler=HandleBoardStatus(board=self,title='RECURSIVE DFS ALGORITHM')
        initial_data = [b.get_data() for b in self.blocks]
        initial_sig = handler.get_state_signature(initial_data)
        visited = {initial_sig} 
        steps=0
        route=[]
        start_time = datetime.now()
                
        stoping_time = timedelta(seconds=300)

        
        future_time = start_time + stoping_time
        print("Starting RECURSIVE DFS...")
        statuses, steps,visited,route = handler.get_statuses(initial_data,steps=steps,visited=visited,route=route)
        if statuses==[] and self.blocks:
            print('no possible moves')
            return
        if statuses=='winning':
            print('Winning immediately!')
            return
        NEW_LIMIT = 25000

        sys.setrecursionlimit(NEW_LIMIT)

        self.recursive_solving(handler, start_time=start_time,future_time=future_time,statuses=statuses,visited=visited,route=route,call_limit=sys.getrecursionlimit(),steps=steps)
        
    def start_bfs_bot(self):
        bot_thread = threading.Thread(
            target=self.solving_by_bfs,   
            daemon=True                    # ينتهي هذا الثريد تلقائياً عند غلق البرنامج
        )
        bot_thread.start()
    def solving_by_bfs(self):
        from handle_board_status import HandleBoardStatus
        
        handler=HandleBoardStatus(board=self,title='BFS ALGORITHM')
        initial_data = [b.get_data() for b in self.blocks]
        initial_sig = handler.get_state_signature(initial_data)
        visited = {initial_sig} 
        steps=0
        route=[]
        start_time = datetime.now()
                
        stoping_time = timedelta(seconds=300)
        # تعريف قائمة انتظار آمنة للخيوط
        statuses_queue = queue.Queue()

        # # الإضافة: تستخدم put()
        # wqueue.put("Data")

        # # الحذف: تستخدم get()
        # data = wqueue.get()
        
        future_time = start_time + stoping_time
        print("Starting BFS...")
        statuses, steps,visited,route = handler.get_statuses(initial_data,steps=steps,visited=visited,route=route)
        if statuses==[] and self.blocks:
            print('no possible moves')
            return
        if statuses=='winning':
            print('Winning immediately!')
            return
        self.extend_queue(statuses_queue, statuses)
        while statuses_queue:
            if datetime.now() >= future_time:
                print("Time limit reached. Stopping the bot.")
                self.stop_bot()
            status=statuses_queue.get()
            if status:
                sts,steps,visited,route =handler.get_statuses(status,steps=steps,visited=visited,route=route)
                if sts=='winning':
                    self.algorithm_solved(
                        label='BFS solving time',
                        start_time=start_time,
                        end_time=datetime.now(),
                        steps=steps,
                        cases=len(visited),
                        route=route
                        )
                    return
                if len(sts)==1 and len(sts[0])<len(status):
                    self.clear_queue(statuses_queue)
                    statuses_queue.put(sts[0])
                else:
                    self.extend_queue(statuses_queue, sts)
        
        
        
    @staticmethod
    def clear_queue(q):# clear_queue(my_queue)
        while not q.empty():
            try:
                q.get_nowait()
            except queue.Empty:
                break
    @staticmethod
    def extend_queue(q, items_to_add):# extend_queue(my_queue, new_statuses)
        for item in items_to_add:
            q.put(item)

    


        


