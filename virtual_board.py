import pygame
from board import Board
from colors import Colors
from block_orientation import BlockOrientation
# سنحتاج لهذا الكلاس البسيط لخداع البلوك بأنه يملك Sprite
class DummySprite:
    def __init__(self, rect):
        self.rect = rect
    def update_visual_state(self, frozen, moves):
        pass # لا نفعل شيئاً بصرياً
    def kill(self):
        pass
class VirtualBoard(Board):
    def __init__(self, length=100, width=100, cell_size=10, TITLE='UnTitled', grid_color=Colors.BLACK.value, fps=60, edge_color=Colors.BROWN2.value, background_color=Colors.BROWN.value, frame_color=Colors.WHITE.value, sidebar_color=Colors.GRAY.value):
        super().__init__(length, width, cell_size, TITLE, grid_color, fps, edge_color, background_color, frame_color, sidebar_color)
        self.build_init_data()
    
    def add_block(self, block):
        for pos in block.position:
            cell = self.get_cell(pos)
            if not cell or self.cell_on_the_corner(cell) or self.cell_on_the_edge(cell):
                return
        
      
        for pos in block.position:
            cell = self.get_cell(pos)
            if cell:
                cell.set_busy()

        if block.orientation == BlockOrientation.UNMOVABLE: # UNMOVABLE
             self.add_unmovable_block_in_the_middle_of_the_board(block)
             return

        
        # 2. الحسابات الدقيقة للموقع والحجم (محاكاة CompositeCell)
        
        # قائمة الإحداثيات RELATIVE التي تحتاجها CompositeCell لحساب الحجم
        # CompositeCell uses relative positions: ( (pos[0]-block.position[0][0])//self.cell_size , ... )
        # بما أننا نعمل على إحداثيات بكسل، دعنا نحسب min/max x/y مباشرة من المواقع المطلقة
        
        min_x_grid, min_y_grid = float('inf'), float('inf')
        max_x_grid, max_y_grid = float('-inf'), float('-inf')
        
        # نجد الحد الأدنى والأقصى للإحداثيات الشبكية المطلقة (بالبكسل)
        for x_grid, y_grid in block.position:
            min_x_grid = min(min_x_grid, x_grid)
            min_y_grid = min(min_y_grid, y_grid)
            max_x_grid = max(max_x_grid, x_grid)
            max_y_grid = max(max_y_grid, y_grid)

        # 3. حساب العرض والطول الكلي للبلوك (بالبكسل)
        # width/height = (max_index - min_index + 1) * cell_size
        
        # العرض الكلي للبلوك بالبكسل
        total_width = (max_x_grid - min_x_grid + self.cell_size) 
        
        # الطول الكلي للبلوك بالبكسل
        total_height = (max_y_grid - min_y_grid + self.cell_size) 

        # 4. تحديد موقع الـ rect (القيمة التي تعتمد عليها دالة move)
        
        # CompositeCell تحدد rect.x و rect.y بناءً على:
        # self.rect.x = start_x + self.min_pixel_x
        # حيث start_x = block.position[0][0] * cell_size (إحداثي البكسل لأول خلية)
        # و min_pixel_x هو إزاحة لأول خلية فعلية إذا كانت الكتلة لا تبدأ عند (0,0) نسبيًا
        
        # لنستخدم موقع أول خلية في البلوك (block.position[0]) كمرجع للبكسل
        # (هذه هي start_x, start_y التي تم تمريرها لـ CompositeCell)
        # start_x_pixel = block.position[0][0] 
        # start_y_pixel = block.position[0][1] 
        
        # الـ min_pixel_x/y في CompositeCell هي إزاحة أول خلية في الكتلة عن موقعها النسبي (0,0)
        # لكن في النهاية، الـ rect يمثل الزاوية العليا اليسرى للكتلة
        
        # موقع rect.x/y يجب أن يكون الموقع البكسلي للخلية التي لها أصغر إحداثي X و Y
        
        final_rect_x = min_x_grid #min_x_grid هو أصغر إحداثي X بالبكسل
        final_rect_y = min_y_grid #min_y_grid هو أصغر إحداثي Y بالبكسل

        # 5. إنشاء DummySprite
        
        dummy_rect = pygame.Rect(final_rect_x, final_rect_y, total_width, total_height)
        
        # 6. الربط بالكائن الوهمي
        self.blocks.append(block)
        block.visual_sprite = DummySprite(dummy_rect)
        #self.block_sprites.add(block.visual_sprite)

    def add_unmovable_block_in_the_middle_of_the_board(self, block):#####
        self.dead_blocks.append(block)
    
    def add_gate(self, gate):
        
        self.gates.append(gate)
        
        for pos in gate.position:
            cell = self.get_cell(pos)
            if cell:
                cell.set_busy()
                cell.set_gate_cell()
    
    def init_board(self, TITLE):
        
       
        self.sideBarWidth = 0
        self.totalWidth = self.pixel_width 
        
        # نحتاج init لكي تعمل Rects والعمليات الحسابية
        if not pygame.get_init():
            pygame.init()
        
        # هام: لا نستخدم set_mode لأنه يفتح نافذة
        screen = None 
        
        # ننشئ سطحاً في الذاكرة فقط (Off-screen surface)
        # هذا ضروري لأن دوال الرسم قد تحتاجه، ولحسابات التموضع
        gameSurface = pygame.Surface((self.pixel_width, self.pixel_length))
        
        sidebarSurface = None

        pygame.display.set_caption(TITLE)
        clock = pygame.time.Clock()
        
        return screen, clock, gameSurface, sidebarSurface
       
    #instead if game loop
    def build_init_data(self):
        self.add_state()
        self.build_edges()
        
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

    def broke_one_ice_for_frozen_blocks(self):
        for block in self.blocks:
            if block.frozen and not block.movable:
                # for sprt in self.block_sprites:
                #         if sprt.start_x==block.position[0][0] and sprt.start_y==block.position[0][1]:
                #             sprite=sprt
                #             break
                block.numberOfMovesToUnFroze-=1
                if block.numberOfMovesToUnFroze < 0:
                    block.numberOfMovesToUnFroze = 0
                #sprite.update_visual_state(block.frozen,block.numberOfMovesToUnFroze)
                if block.numberOfMovesToUnFroze==0:
                    block.frozen = False
                    block.movable=True
                    #sprite.update_visual_state(False,0)
                    #sprite.movable=True





    # def create_cells(self):
    #     return super().create_cells()
    # def cell_on_the_corner(self, cell):
    #     return super().cell_on_the_corner(cell)
    # def cell_on_the_edge(self, cell):
    #     return super().cell_on_the_edge(cell)
    # def add_unmovable_block(self, cell):
    #     return super().add_unmovable_block(cell)
    # def remove_block(self, block):
    #     return super().remove_block(block)
    # def collision(self, block=None, gate=None):
    #     return super().collision(block, gate)
    # def get_cell(self, position):
    #     return super().get_cell(position)
    # def build_edges(self):
    #     return super().build_edges()
    # def broke_one_ice_for_frozen_blocks(self):
    #     return super().broke_one_ice_for_frozen_blocks()
    # def switch_active_block(self):##### we can cancel it but then we should modify alot of functions that use it
    #     return super().switch_active_block()
    # def add_state(self):
    #     return super().add_state()
    # def returning_to_initial_state(self):
    #     return super().returning_to_initial_state()
    # def undo_step(self):
    #     return super().undo_step()
    # def restore_board_state(self, state_data):
    #     return super().restore_board_state(state_data)
    # def update_cells(self, old_pos, new_pos, free_only=False, busy_only=False):
    #     return super().update_cells(old_pos, new_pos, free_only, busy_only)
    # def full_rebuild(self, state_data):
    #     return super().full_rebuild(state_data)
    # def winning_the_game(self):
    #     return super().winning_the_game()
    ### draw winning screen
    
    
    
    



