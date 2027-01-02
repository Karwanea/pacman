from mazegenerator import MazeGenerator
import settings
import pygame
import random


class Maze:
    def __init__(self):
        self.generator = MazeGenerator(
            size=(settings.MAZE_COLS, settings.MAZE_ROWS),
            perfect=settings.MAZE_PERFECT,
            seed=settings.MAZE_SEED
        )
        self.maze = self.generator.maze
        self.entry = self.generator.maze_entry
        self.exit = self.generator.maze_exit
        self.pac_walls = self.pacman_walls()
        self.time = 0

    def info_walls(self, player_x, player_y):
        walls = self.maze[player_y][player_x]

        north = bool(walls & 1)
        east = bool(walls & 2)
        south = bool(walls & 4)
        west = bool(walls & 8)

        return north, east, south, west

    def pacman_walls(self):
        pac_walls = {}

        for y, row in enumerate(self.maze):
            for x, walls in enumerate(row):
                pac_walls[(x, y)] = self.info_walls(x, y)

        return pac_walls

    def can_we_move(self, player_x, player_y, direction):
        current_walls = self.pac_walls[(player_x, player_y)]

        if direction == "east":
            if player_x < settings.MAZE_COLS - 1:
                next_walls = self.pac_walls[(player_x + 1, player_y)]
                if not current_walls[1] and not next_walls[3]:
                    return True

        elif direction == "west":
            if player_x > 0:
                next_walls = self.pac_walls[(player_x - 1, player_y)]
                if not current_walls[3] and not next_walls[1]:
                    return True

        elif direction == "south":
            if player_y < settings.MAZE_ROWS - 1:
                next_walls = self.pac_walls[(player_x, player_y + 1)]
                if not current_walls[2] and not next_walls[0]:
                    return True

        elif direction == "north":
            if player_y > 0:
                next_walls = self.pac_walls[(player_x, player_y - 1)]
                if not current_walls[0] and not next_walls[2]:
                    return True

        return False

    def draw_maze(self, screen):
        for y, row in enumerate(self.maze):
            for x, walls in enumerate(row):
                x1 = settings.MARGIN_X + x * settings.CELL_SIZE
                y1 = settings.MARGIN_Y + y * settings.CELL_SIZE

                x2 = x1 + settings.CELL_SIZE
                y2 = y1 + settings.CELL_SIZE

                if walls & 1:
                    pygame.draw.line(
                        screen, (40, 100, 255), (x1, y1), (x2, y1), 3
                    )

                if walls & 2:
                    pygame.draw.line(
                        screen, (40, 100, 255), (x2, y1), (x2, y2), 3
                    )

                if walls & 4:
                    pygame.draw.line(
                        screen, (40, 100, 255), (x1, y2), (x2, y2), 3
                    )

                if walls & 8:
                    pygame.draw.line(
                        screen, (40, 100, 255), (x1, y1), (x1, y2), 3
                    )

    def draw_marker(self, screen, position, color):
        x, y = position

        center_x = (
            settings.MARGIN_X
            + x * settings.CELL_SIZE
            + settings.CELL_SIZE // 2
        )

        center_y = (
            settings.MARGIN_Y
            + y * settings.CELL_SIZE
            + settings.CELL_SIZE // 2
        )

        pygame.draw.circle(
            screen,
            color,
            (center_x, center_y),
            settings.CELL_SIZE // 5
        )


class WriteDuringTheMaze:
    def __init__(self, screen):
        self.screen = screen
        self.width = settings.WINDOW_WIDTH
        self.height = settings.WINDOW_HEIGHT
        self.middle_y = settings.WINDOW_HEIGHT // 2
        self.middle_x = settings.WINDOW_WIDTH // 2
        self.font = pygame.font.Font("fonts/police_pacman.ttf", 15)
        self.timer_initializer = False

    def draw_score(self, score):
        self.score_text = self.font.render(f"score : {score}", True, "white")
        self.score_text_pos = self.score_text.get_rect(
            center=(self.middle_x - 300, self.middle_y - 500)
        )
        self.screen.blit(self.score_text, self.score_text_pos)

    def reset_timer(self):
        self.timer_initializer = False

    def draw_time(self, dt, time_start, pause_state):
        if not self.timer_initializer:
            self.time = time_start
            self.timer_initializer = True
        elif self.timer_initializer:
            if pause_state:
                self.time = self.time
            elif not pause_state:
                self.time -= dt

        self.time_text = self.font.render(
            f"time : {int(self.time)}", True, "white"
        )

        self.time_text_pos = self.time_text.get_rect(
            center=(self.middle_x - 100, self.middle_y - 500)
        )

        self.screen.blit(self.time_text, self.time_text_pos)
        return self.time

    def draw_lifes(self, lifes):
        self.lifes_text = self.font.render(
            f"lifes : {lifes}", True, "white"
        )
        self.lifes_text_pos = self.lifes_text.get_rect(
            center=(
                self.middle_x + 100,
                self.middle_y - 500
            )
        )
        self.screen.blit(self.lifes_text, self.lifes_text_pos)

    def draw_level(self):
        self.level_text = self.font.render(
            f"level : {settings.ACTUAL_LEVEL}",
            True,
            "white"
        )
        self.level_text_pos = self.level_text.get_rect(
            center=(
                self.middle_x,
                self.middle_y + 500
            )
        )
        self.screen.blit(self.level_text, self.level_text_pos)


class LevelManager:
    def __init__(self):
        self.level = settings.ACTUAL_LEVEL
        self.times = settings.ACTUAL_TIMES

    def level_manager(self):
        settings.ACTUAL_LEVEL += 1
        self.seed_manager()
        self.times_manager()

    def seed_manager(self):
        if settings.ACTUAL_LEVEL == 1:
            settings.MAZE_SEED = 44
        elif settings.ACTUAL_LEVEL >= 2 and settings.ACTUAL_LEVEL <= 10:
            settings.MAZE_SEED = random.randint(1, 1000)

    def times_manager(self):
        if settings.ACTUAL_LEVEL == 1:
            settings.ACTUAL_TIMES = 300
        elif settings.ACTUAL_LEVEL == 2:
            settings.ACTUAL_TIMES = 280
        elif settings.ACTUAL_LEVEL == 3:
            settings.ACTUAL_TIMES = 260
        elif settings.ACTUAL_LEVEL == 4:
            settings.ACTUAL_TIMES = 240
        elif settings.ACTUAL_LEVEL == 5:
            settings.ACTUAL_TIMES = 220
        elif settings.ACTUAL_LEVEL == 6:
            settings.ACTUAL_TIMES = 200
        elif settings.ACTUAL_LEVEL == 7:
            settings.ACTUAL_TIMES = 180
        elif settings.ACTUAL_LEVEL == 8:
            settings.ACTUAL_TIMES = 160
        elif settings.ACTUAL_LEVEL == 9:
            settings.ACTUAL_TIMES = 120
        elif settings.ACTUAL_LEVEL == 10:
            settings.ACTUAL_TIMES = 90
