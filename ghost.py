import pygame
import import_image
import settings
import maze
from collections import deque


class GhostMouvement:

    def __init__(self, 
            screen, cheat_mode=None
    ):
        pygame.init()
        self.screen = screen
        self.cheat_mode = cheat_mode
        # self.pause_state = pause_state
        self.red_right_1 = pygame.transform.scale(import_image.img_red_right_1, (35, 35))
        self.red_right_2 = pygame.transform.scale(import_image.img_red_right_2, (35, 35))
        self.red_left_1 = pygame.transform.scale(import_image.img_red_left_1, (35, 35))
        self.red_left_2 = pygame.transform.scale(import_image.img_red_left_2, (35, 35))
        self.red_up_1 = pygame.transform.scale(import_image.img_red_up_1, (35, 35))
        self.red_up_2 = pygame.transform.scale(import_image.img_red_up_2, (35, 35))
        self.red_down_1 = pygame.transform.scale(import_image.img_red_down_1, (35, 35))
        self.red_down_2 = pygame.transform.scale(import_image.img_red_down_2, (35, 35))

        self.blue_right_1 = pygame.transform.scale(import_image.img_blue_right_1, (35, 35))
        self.blue_right_2 = pygame.transform.scale(import_image.img_blue_right_2, (35, 35))
        self.blue_left_1 = pygame.transform.scale(import_image.img_blue_left_1, (35, 35))
        self.blue_left_2 = pygame.transform.scale(import_image.img_blue_left_2, (35, 35))
        self.blue_up_1 = pygame.transform.scale(import_image.img_blue_up_1, (35, 35))
        self.blue_up_2 = pygame.transform.scale(import_image.img_blue_up_2, (35, 35))
        self.blue_down_1 = pygame.transform.scale(import_image.img_blue_down_1, (35, 35))
        self.blue_down_2 = pygame.transform.scale(import_image.img_blue_down_2, (35, 35))

        self.orange_right_1 = pygame.transform.scale(import_image.img_orange_right_1, (35, 35))
        self.orange_right_2 = pygame.transform.scale(import_image.img_orange_right_2, (35, 35))
        self.orange_left_1 = pygame.transform.scale(import_image.img_orange_left_1, (35, 35))
        self.orange_left_2 = pygame.transform.scale(import_image.img_orange_left_2, (35, 35))
        self.orange_up_1 = pygame.transform.scale(import_image.img_orange_up_1, (35, 35))
        self.orange_up_2 = pygame.transform.scale(import_image.img_orange_up_2, (35, 35))
        self.orange_down_1 = pygame.transform.scale(import_image.img_orange_down_1, (35, 35))
        self.orange_down_2 = pygame.transform.scale(import_image.img_orange_down_2, (35, 35))

        self.pink_right_1 = pygame.transform.scale(import_image.img_pink_right_1, (35, 35))
        self.pink_right_2 = pygame.transform.scale(import_image.img_pink_right_2, (35, 35))
        self.pink_left_1 = pygame.transform.scale(import_image.img_pink_left_1, (35, 35))
        self.pink_left_2 = pygame.transform.scale(import_image.img_pink_left_2, (35, 35))
        self.pink_up_1 = pygame.transform.scale(import_image.img_pink_up_1, (35, 35))
        self.pink_up_2 = pygame.transform.scale(import_image.img_pink_up_2, (35, 35))
        self.pink_down_1 = pygame.transform.scale(import_image.img_pink_down_1, (35, 35))
        self.pink_down_2 = pygame.transform.scale(import_image.img_pink_down_2, (35, 35))


        offset = (settings.CELL_SIZE - 35) // 2

        self.ghost_pos_red = pygame.Vector2(
            settings.MARGIN_X + offset,
            settings.MARGIN_Y + offset
        )

        self.ghost_pos_blue = pygame.Vector2(
            settings.MARGIN_X + (settings.MAZE_COLS - 1) * settings.CELL_SIZE + offset,
            settings.MARGIN_Y + offset
        )

        self.ghost_pos_orange = pygame.Vector2(
            settings.MARGIN_X + offset,
            settings.MARGIN_Y + (settings.MAZE_ROWS - 1) * settings.CELL_SIZE + offset
        )

        self.ghost_pos_pink = pygame.Vector2(
            settings.MARGIN_X + (settings.MAZE_COLS - 1) * settings.CELL_SIZE + offset,
            settings.MARGIN_Y + (settings.MAZE_ROWS - 1) * settings.CELL_SIZE + offset
        )

        self.ghosts = {
            "red": {
                "maze_pos": (0, 0),
                "direction": (0, 0),
                "distance": 0,
                "reference_pos": self.ghost_pos_red.copy()
            },
            "blue": {
                "maze_pos": (settings.MAZE_COLS - 1, 0),
                "direction": (0, 0),
                "distance": 0,
                "reference_pos": self.ghost_pos_blue.copy()
            },
            "orange": {
                "maze_pos": (0, settings.MAZE_ROWS - 1),
                "direction": (0, 0),
                "distance": 0,
                "reference_pos": self.ghost_pos_orange.copy()
            },
            "pink": {
                "maze_pos": (
                    settings.MAZE_COLS - 1,
                    settings.MAZE_ROWS - 1
                ),
                "direction": (0, 0),
                "distance": 0,
                "reference_pos": self.ghost_pos_pink.copy()
            }
        }

        self.speed = 100

        self.mouv_ghost_red = True
        self.mouv_ghost_blue = False
        self.mouv_ghost_orange = True
        self.mouv_ghost_pink = False

        self.anim_timer_ghost_red = 0
        self.anim_timer_ghost_blue = 0
        self.anim_timer_ghost_orange = 0
        self.anim_timer_ghost_pink = 0

    def switch_image(self, anim_timer_ghost, ghost_pos, mouv_ghost, version_1, version_2):
        if anim_timer_ghost >= 0.2:
            mouv_ghost = not mouv_ghost
            anim_timer_ghost -= 0.2
        if mouv_ghost == True:
            self.screen.blit(version_1, (ghost_pos))
        if not mouv_ghost:
            self.screen.blit(version_2, (ghost_pos))
        return anim_timer_ghost, mouv_ghost



    def draw_ghost(self, red_direction, blue_direction, orange_direction, pink_direction, pause_state, dt):
        if self.cheat_mode is not None and self.cheat_mode.ghost_mode:
            red_direction = (0, 0)
            blue_direction = (0, 0)
            orange_direction = (0, 0)
            pink_direction = (0, 0)

        self.anim_timer_ghost_red += dt
        self.anim_timer_ghost_blue += dt
        self.anim_timer_ghost_orange += dt
        self.anim_timer_ghost_pink += dt
        if red_direction == (0, -1):
            self.anim_timer_ghost_red, self.mouv_ghost_red = self.switch_image(self.anim_timer_ghost_red, self.ghost_pos_red, self.mouv_ghost_red, self.red_up_1, self.red_up_2)
        elif red_direction == (0, 1):
            self.anim_timer_ghost_red, self.mouv_ghost_red = self.switch_image(self.anim_timer_ghost_red, self.ghost_pos_red, self.mouv_ghost_red, self.red_down_1, self.red_down_2)
        elif red_direction == (-1, 0):
            self.anim_timer_ghost_red, self.mouv_ghost_red = self.switch_image(self.anim_timer_ghost_red, self.ghost_pos_red, self.mouv_ghost_red, self.red_left_1, self.red_left_2)
        elif red_direction == (1, 0):
            self.anim_timer_ghost_red, self.mouv_ghost_red = self.switch_image(self.anim_timer_ghost_red, self.ghost_pos_red, self.mouv_ghost_red, self.red_right_1, self.red_right_2)
        elif red_direction == (0, 0):
            self.anim_timer_ghost_red, self.mouv_ghost_red = self.switch_image(self.anim_timer_ghost_red, self.ghost_pos_red, self.mouv_ghost_red, self.red_up_1, self.red_up_2)

        if blue_direction == (0, -1):
            self.anim_timer_ghost_blue, self.mouv_ghost_blue = self.switch_image(self.anim_timer_ghost_blue, self.ghost_pos_blue, self.mouv_ghost_blue, self.blue_up_1, self.blue_up_2)
        elif blue_direction == (0, 1):
            self.anim_timer_ghost_blue, self.mouv_ghost_blue = self.switch_image(self.anim_timer_ghost_blue, self.ghost_pos_blue, self.mouv_ghost_blue, self.blue_down_1, self.blue_down_2)
        elif blue_direction == (-1, 0):
            self.anim_timer_ghost_blue, self.mouv_ghost_blue = self.switch_image(self.anim_timer_ghost_blue, self.ghost_pos_blue, self.mouv_ghost_blue, self.blue_left_1, self.blue_left_2)
        elif blue_direction == (1, 0):
            self.anim_timer_ghost_blue, self.mouv_ghost_blue = self.switch_image(self.anim_timer_ghost_blue, self.ghost_pos_blue, self.mouv_ghost_blue, self.blue_right_1, self.blue_right_2)
        elif blue_direction == (0, 0):
            self.anim_timer_ghost_blue, self.mouv_ghost_blue = self.switch_image(self.anim_timer_ghost_blue, self.ghost_pos_blue, self.mouv_ghost_blue, self.blue_up_1, self.blue_up_2)
        
        if orange_direction == (0, -1):
            self.anim_timer_ghost_orange, self.mouv_ghost_orange = self.switch_image(self.anim_timer_ghost_orange, self.ghost_pos_orange, self.mouv_ghost_orange, self.orange_up_1, self.orange_up_2)
        elif orange_direction == (0, 1):
            self.anim_timer_ghost_orange, self.mouv_ghost_orange = self.switch_image(self.anim_timer_ghost_orange, self.ghost_pos_orange, self.mouv_ghost_orange, self.orange_down_1, self.orange_down_2)
        elif orange_direction == (-1, 0):
            self.anim_timer_ghost_orange, self.mouv_ghost_orange = self.switch_image(self.anim_timer_ghost_orange, self.ghost_pos_orange, self.mouv_ghost_orange, self.orange_left_1, self.orange_left_2)
        elif orange_direction == (1, 0):
            self.anim_timer_ghost_orange, self.mouv_ghost_orange = self.switch_image(self.anim_timer_ghost_orange, self.ghost_pos_orange, self.mouv_ghost_orange, self.orange_right_1, self.orange_right_2)
        elif orange_direction == (0, 0):
            self.anim_timer_ghost_orange, self.mouv_ghost_orange = self.switch_image(self.anim_timer_ghost_orange, self.ghost_pos_orange, self.mouv_ghost_orange, self.orange_up_1, self.orange_up_2)
        
        if pink_direction == (0, -1):
            self.anim_timer_ghost_pink, self.mouv_ghost_pink = self.switch_image(self.anim_timer_ghost_pink, self.ghost_pos_pink, self.mouv_ghost_pink, self.pink_up_1, self.pink_up_2)
        elif pink_direction == (0, 1):
            self.anim_timer_ghost_pink, self.mouv_ghost_pink = self.switch_image(self.anim_timer_ghost_pink, self.ghost_pos_pink, self.mouv_ghost_pink, self.pink_down_1, self.pink_down_2)
        elif pink_direction == (-1, 0):
            self.anim_timer_ghost_pink, self.mouv_ghost_pink = self.switch_image(self.anim_timer_ghost_pink, self.ghost_pos_pink, self.mouv_ghost_pink, self.pink_left_1, self.pink_left_2)
        elif pink_direction == (1, 0):
            self.anim_timer_ghost_pink, self.mouv_ghost_pink = self.switch_image(self.anim_timer_ghost_pink, self.ghost_pos_pink, self.mouv_ghost_pink, self.pink_right_1, self.pink_right_2)
        elif pink_direction == (0, 0):
            self.anim_timer_ghost_pink, self.mouv_ghost_pink = self.switch_image(self.anim_timer_ghost_pink, self.ghost_pos_pink, self.mouv_ghost_pink, self.pink_up_1, self.pink_up_2)

    def find_path(self, ghost_pos: tuple[int, int], player_pos, maze):
        queue = deque()
        visited = set()

        queue.append(ghost_pos)
        visited.add(ghost_pos)
        came_from = {}
        came_from[ghost_pos] = None
        while queue:
            current = queue.popleft()
            if current == player_pos:
                path = []
                current = player_pos

                while current is not None:
                    path.append(current)
                    current = came_from[current]

                path.reverse()
                return path

            directions = {
                    (0, -1): "north",
                    (0, 1): "south",
                    (-1, 0): "west",
                    (1, 0): "east"
            }
            for direction, direction_name in directions.items():
                next_x = current[0] + direction[0]
                next_y = current[1] + direction[1]
                next_pos = (next_x, next_y)
                if next_pos not in visited and maze.can_we_move(current[0], current[1], direction_name):
                    visited.add(next_pos)
                    came_from[next_pos] = current
                    queue.append(next_pos)

        return None