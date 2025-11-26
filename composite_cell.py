from pygame.sprite import Sprite
import pygame
from block_orientation import BlockOrientation 
from colors import Colors

ARROW_H = None
ARROW_V = None
ARROW_LOADED = False


GAME_FONT = None
FONT_SIZE = 0

class CompositeCell(Sprite):
    def __init__(self, color, positions, cell_size, start_x, start_y,movable=True,block_logic=None):
        super().__init__()
        self.color = color
        self.cell_size = cell_size
        self.block_logic = block_logic
        self.click_offset = (0, 0) 
        self.parts = [] 
        self.movable = movable
        self.start_x = start_x
        self.start_y = start_y
        
       
        self.is_frozen = block_logic.frozen if block_logic else False
        self.unfreeze_moves = block_logic.numberOfMovesToUnFroze if block_logic else 0
        
        self.ice_color = Colors.ICE.value 
        
       
        self.orientation = block_logic.orientation if block_logic else None
        
        
        global ARROW_H, ARROW_V, ARROW_LOADED, GAME_FONT, FONT_SIZE
        if not ARROW_LOADED:
            try:
                
                FONT_SIZE = int(cell_size * 0.5)
                GAME_FONT = pygame.font.Font(None, FONT_SIZE)

                
                temp_h = pygame.image.load('assets/images/arrow_h.png').convert_alpha() 
                temp_v = pygame.image.load('assets/images/arrow_v.svg').convert_alpha() 
                
               
                ARROW_SCALE_FACTOR = 0.46 
                arrow_base_size = int(cell_size * ARROW_SCALE_FACTOR) 
                
               
                ARROW_H = pygame.transform.scale(temp_h, (arrow_base_size * 2, arrow_base_size)) 
                
                
                ARROW_V = pygame.transform.scale(temp_v, (arrow_base_size*1.3, arrow_base_size * 1.7)) 
                
                ARROW_LOADED = True
            except pygame.error as e:
                print(f"ERROR: Could not load assets (images or font). {e}")
        
     
        min_x, min_y = float('inf'), float('inf')
        max_x, max_y = float('-inf'), float('-inf')
        
      
        for dx, dy in positions:
            min_x = min(min_x, dx)
            min_y = min(min_y, dy)
            max_x = max(max_x, dx)
            max_y = max(max_y, dy)
            
           
            self.parts.append(pygame.Rect(dx * cell_size, dy * cell_size, cell_size, cell_size))
        
        
        self.min_pixel_x = min_x * cell_size
        self.min_pixel_y = min_y * cell_size

        
        self.width = (max_x - min_x + 1) * cell_size
        self.height = (max_y - min_y + 1) * cell_size
        
       
        self.image = pygame.Surface([self.width, self.height], pygame.SRCALPHA, 32)
        
        
        self._redraw_image()
        
        
        # self.rect = self.image.get_rect()
        # self.rect.x = start_x
        # self.rect.y = start_y

        self.rect = self.image.get_rect()
        self.rect.x = start_x + self.min_pixel_x
        self.rect.y = start_y + self.min_pixel_y
 
        
        self.dragging = False

    def _redraw_image(self):
        self.image.fill((0, 0, 0, 0))
        
        
        for part_rect in self.parts:
           
            local_x = part_rect.x - self.min_pixel_x 
            local_y = part_rect.y - self.min_pixel_y
            
            
            current_color = self.ice_color if self.is_frozen else self.color
            
            
            pygame.draw.rect(self.image, current_color, 
                             (local_x, local_y, self.cell_size, self.cell_size))
                    
            
            if self.is_frozen and self.unfreeze_moves > 0 and GAME_FONT:
                self._draw_unfreeze_count(local_x, local_y)

        
        if not self.is_frozen:
            self._draw_directional_arrow()
            
    
    def update_visual_state(self, new_frozen_state, new_unfreeze_moves):
        
        self.is_frozen = new_frozen_state
        self.unfreeze_moves = new_unfreeze_moves
        self._redraw_image()


    def _draw_directional_arrow(self):
        
        
        if not ARROW_LOADED or not self.block_logic or self.is_frozen:
            return

        arrow_img = None
        
        
        if self.orientation == BlockOrientation.HORIZONTAL:
            arrow_img = ARROW_H
            
        elif self.orientation == BlockOrientation.VERTICAL:
            arrow_img = ARROW_V
            
       
        if arrow_img is None:
            return
        
        
        for part_rect in self.parts:
           
            local_x = part_rect.x - self.min_pixel_x 
            local_y = part_rect.y - self.min_pixel_y
            
           
            cell_center_x = local_x + (self.cell_size // 2)
            cell_center_y = local_y + (self.cell_size // 2)

            
            arrow_rect = arrow_img.get_rect(center=(cell_center_x, cell_center_y))
            
            
            self.image.blit(arrow_img, arrow_rect)
            
    def _draw_unfreeze_count(self, local_x, local_y):
        
        
        if not GAME_FONT:
            return

       
        text_surface = GAME_FONT.render(str(self.unfreeze_moves), True, (0, 0, 0)) 
        text_rect = text_surface.get_rect()

        
        cell_center_x = local_x + (self.cell_size // 2)
        cell_center_y = local_y + (self.cell_size // 2)

       
        text_rect.center = (cell_center_x, cell_center_y)
        
        self.image.blit(text_surface, text_rect)



