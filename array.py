import pygame, sys
from characters import*
from game import*
class position:
    def __init__(self):
        self.pos = [{1 , 0 , 0 , 0 , 0 , 0 , 0 , 0} ,
                    {2 , 0 , 0 , 0 , 0 , 0 , 0 , 9} ,
                    {3 , 0 , 0 , 0 , 0 , 0 , 0 , 0} ,
                    {4 , 0 , 0 , 0 , 0 , 0 , 0 , 0}]

    def move(self, old_pos, new_pos, char):
        if (new_pos[0] - old_pos[0]) + (new_pos[1] - old_pos[1]) > char.get_speed():
            return False
        if self.pos[new_pos] != 0:
            return False
        else:
            self.pos[old_pos] = 0
            self.pos[new_pos] = char.get_pos_code()

class grid:
    def __init__(self, x, y, get_po):
        self.x = x
        self.y = y
        self.get_pos = get_po
        self.clicked = False
        self.grid = pygame.Rect(x, y, 152, 128)

    def draw(self, screen):
        pos = pygame.mouse.get_pos()
        if self.grid.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                self.clicked = True
                pygame.quit()
                sys.exit()
