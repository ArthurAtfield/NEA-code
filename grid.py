import pygame
class grid:
    def __init__(self, x, y, get_po):
        self.x = x
        self.y = y
        self.get_pos = get_po
        self.clicked = False
        self.grids = pygame.Rect(x, y, 152, 128)
