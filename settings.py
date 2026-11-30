import pygame


WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 1200

MAZE_WIDTH = 800
MAZE_HEIGHT = 800


middle_x = WINDOW_WIDTH  / 2
middle_y = WINDOW_HEIGHT / 2


circle_pos = pygame.Vector2(middle_x, middle_y)

rect_pos = pygame.Rect(200, 200, 800, 800)

player_pos = pygame.Vector2(200, 200)

ghost_pos = pygame.Vector2(400, 400)

player_mouv = pygame.Vector2(1, 0)
