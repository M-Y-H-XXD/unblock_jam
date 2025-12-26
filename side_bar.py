import pygame
from colors import Colors

class Sidebar:
    def __init__(self,sidebarSurface,sideBarHeight,sideBarWidth,sidebar_color,font_color=Colors.WHITE.value,board=None):
        self.sidebarSurface=sidebarSurface
        self.sideBarHeight=sideBarHeight
        self.sideBarWidth=sideBarWidth
        self.sidebar_color=sidebar_color
        self.big_font_size=int(self.sideBarHeight//24)
        self.small_font_size=int(self.sideBarHeight//30)
        self.font_color=font_color
        self.icon_size=self.sideBarHeight//30
        self.board=board
        self.one_unit=self.sideBarHeight//11 # splite the sidebar to 11 parts
    def create_sidebar(self):
        
        left_indentation=self.sideBarWidth//30#pixel
        mid_sidebar=self.sideBarWidth//2
        right_indentation=self.sideBarWidth-left_indentation
        
        self.sidebarSurface.fill(self.sidebar_color)

       
        font = pygame.font.Font(None, self.big_font_size)
        text = font.render("dash board", True, self.font_color)
        
        self.sidebarSurface.blit(text, (self.sideBarWidth//3,self.pos_of_unit(0,self.one_unit))) 
        
        font_subtitle = pygame.font.Font(None, self.small_font_size)
        to_move_texxt = font_subtitle.render("to move press:", True, self.font_color)
        
        self.sidebarSurface.blit(to_move_texxt, (left_indentation,self.pos_of_unit(self.one_unit,self.one_unit*2))) 
        
        font_subtitle = pygame.font.Font(None, self.small_font_size)
        to_move_texxt = font_subtitle.render("W  A  S  D", True, Colors.FUCHSIA.value)
        
        self.sidebarSurface.blit(to_move_texxt, (mid_sidebar,self.pos_of_unit(self.one_unit,self.one_unit*2))) 
        
        font_subtitle = pygame.font.Font(None, self.small_font_size)
        to_move_texxt = font_subtitle.render("to change press", True, self.font_color)
        
        self.sidebarSurface.blit(to_move_texxt, (left_indentation,self.pos_of_unit(self.one_unit*2,self.one_unit*3))) 
        
        font_subtitle = pygame.font.Font(None, self.small_font_size)
        to_move_texxt = font_subtitle.render("TAP", True, Colors.FUCHSIA.value)
        
        self.sidebarSurface.blit(to_move_texxt, (mid_sidebar,self.pos_of_unit(self.one_unit*2,self.one_unit*3))) 
        

        font_subtitle = pygame.font.Font(None, self.small_font_size)
        to_move_texxt = font_subtitle.render("comands:", True, self.font_color)
        
        self.sidebarSurface.blit(to_move_texxt, (left_indentation,self.pos_of_unit(self.one_unit*3,self.one_unit*4))) 

        #adding buttons
        
        retry_button_rect = self.draw_button(
            self.sidebarSurface, 
            label="retry", 
            rect_x=left_indentation*2,
            rect_y=self.pos_of_unit(self.one_unit*4,self.one_unit*5),
            background_color=Colors.PURPLE.value   
        )
        self.board.sidebar_button_rects.update({
            'retry':retry_button_rect
        })
        
    
        undo_button_rect = self.draw_button(
            self.sidebarSurface,
            label="step back", 
            rect_x=left_indentation*2,
            rect_y=self.pos_of_unit(self.one_unit*5,self.one_unit*6),
            background_color=Colors.PURPLE.value
            
        )
        self.board.sidebar_button_rects.update({
            'undo':undo_button_rect
        })
        left_rect_x=left_indentation*2
        right_rect_x=left_rect_x+(self.sideBarWidth /2.2988)+left_rect_x/2
        
        solving_dfs_button_rect=self.draw_button(
            self.sidebarSurface,
            label='DFS',
            rect_x=left_rect_x,
            rect_y=self.pos_of_unit(self.one_unit*6,self.one_unit*7),
            background_color=Colors.PURPLE.value,
            width=True
        )
        self.board.sidebar_button_rects.update({
            'solving_dfs':solving_dfs_button_rect
        })
        solving_recursive_dfs_button_rect=self.draw_button(
            self.sidebarSurface,
            label='RECURSIVE DFS',
            rect_x=right_rect_x,
            rect_y=self.pos_of_unit(self.one_unit*6,self.one_unit*7),
            background_color=Colors.PURPLE.value,
            width=True
        )
        self.board.sidebar_button_rects.update({
            'solving_recursive_dfs':solving_recursive_dfs_button_rect
        })
        solving_bfs_button_rect=self.draw_button(
            self.sidebarSurface,
            label='BFS',
            rect_x=left_rect_x,
            rect_y=self.pos_of_unit(self.one_unit*7,self.one_unit*8),
            background_color=Colors.PURPLE.value,
            width=True
        )
        self.board.sidebar_button_rects.update({
            'solving_bfs':solving_bfs_button_rect
        })
        solving_ucs_button_rect=self.draw_button(
            self.sidebarSurface,
            label='UCS',
            rect_x=right_rect_x,
            rect_y=self.pos_of_unit(self.one_unit*7,self.one_unit*8),
            background_color=Colors.PURPLE.value,
            width=True
        )
        self.board.sidebar_button_rects.update({
            'solving_ucs':solving_ucs_button_rect
        })
        solving_ucs_button_rect=self.draw_button(
            self.sidebarSurface,
            label='HILL CLIMBING',
            rect_x=left_rect_x,
            rect_y=self.pos_of_unit(self.one_unit*8,self.one_unit*9),
            background_color=Colors.PURPLE.value,
            width=True
        )
        self.board.sidebar_button_rects.update({
            'solving_hill_climbing':solving_ucs_button_rect
        })
        solving_ucs_button_rect=self.draw_button(
            self.sidebarSurface,
            label='A*',
            rect_x=right_rect_x,
            rect_y=self.pos_of_unit(self.one_unit*8,self.one_unit*9),
            background_color=Colors.PURPLE.value,
            width=True
        )
        self.board.sidebar_button_rects.update({
            'solving_a*':solving_ucs_button_rect
        })
        solving_ucs_button_rect=self.draw_button(
            self.sidebarSurface,
            label='OA*',
            rect_x=left_rect_x,
            rect_y=self.pos_of_unit(self.one_unit*9,self.one_unit*10),
            background_color=Colors.PURPLE.value,
            width=True
        )
        self.board.sidebar_button_rects.update({
            'solving_oa*':solving_ucs_button_rect
        })

    # put the obj in middle of unit
    @staticmethod
    def pos_of_unit(start,end):
        return (start+end)//2

    def draw_button(self, surface, rect_x=0, rect_y=0, label='', background_color=Colors.DARKBLUE.value,border_color=(200, 200, 200),text_color=Colors.WHITE.value,width=False):
        if width:
            rect_width= self.sideBarWidth /2.2988
        else:
            rect_width= self.sideBarWidth /1.1494
        rect_height=self.sideBarWidth //9.333
       
        font_button_label = pygame.font.Font(None, self.small_font_size)

       
        button_rect = pygame.Rect(rect_x, rect_y,rect_width,rect_height)
            
       
        pygame.draw.rect(surface, background_color, button_rect, 0, border_radius=20)
        pygame.draw.rect(surface,border_color , button_rect, 2, border_radius=20) 

       
        text_label = font_button_label.render(label, True,text_color)
            
       
        text_rect = text_label.get_rect(center=button_rect.center)
        
       
        surface.blit(text_label, text_rect)
            
        return button_rect