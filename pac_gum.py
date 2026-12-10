import pygame
import settings
import random


class Pacgum:
    def __init__(self, maze):
        self.maze = maze

    def pacgum_positions(self):

        positions = self.pacgum_all_cells()

        positions = self.pacgum_remove_42(positions)
        positions = self.pacgum_remove_player(positions)
        positions = self.pacgum_remove_ghosts_supergum(positions)
        positions = self.pacgum_remove_5percent(positions)

        super_pacgum_positions = self.pacgum_special()

        return positions, super_pacgum_positions

    def pacgum_all_cells(self):
        positions = []

        for y, row in enumerate(self.maze):
            for x, cell in enumerate(row):
                positions.append((x, y))

        return positions

    def pacgum_remove_42(self, positions):
        valid_positions = []

        for x, y in positions:
            if self.maze[y][x] != 15:
                valid_positions.append((x, y))

        return valid_positions

    def pacgum_remove_player(self, positions):
        player_x = settings.MAZE_COLS // 2 - 1
        player_y = settings.MAZE_ROWS // 2 - 1

        player_position = (player_x, player_y)

        if player_position in positions:
            positions.remove(player_position)

        return positions

    def pacgum_remove_ghosts_supergum(self, positions):
        last_x = settings.MAZE_COLS - 1
        last_y = settings.MAZE_ROWS - 1

        ghost_supergum_positions = [
            (0, 0),
            (last_x, 0),
            (0, last_y),
            (last_x, last_y),
            (1, 0),
            (last_x, 1),
            (0, last_y - 1),
            (last_x - 1, last_y)
        ]

        for position in ghost_supergum_positions:
            if position in positions:
                positions.remove(position)

        return positions

    def pacgum_remove_5percent(self, positions):
        remove_count = int(len(positions) * 0.05)

        remove_positions = random.sample(positions, remove_count)

        for position in remove_positions:
            positions.remove(position)

        return positions

    def pacgum_special(self):
        last_x = settings.MAZE_COLS - 1
        last_y = settings.MAZE_ROWS - 1

        super_pacgum_positions = [
            (1, 0),
            (last_x, 1),
            (0, last_y - 1),
            (last_x - 1, last_y)
        ]

        return super_pacgum_positions

    def eat_pacgum(self, player_pos, pacgum_pos, super_pacgum_pos, score):

        if player_pos in pacgum_pos:
            pacgum_pos.remove(player_pos)
            score += settings.PACGUM_SCORE

        elif player_pos in super_pacgum_pos:
            super_pacgum_pos.remove(player_pos)
            score += settings.SUPER_PACGUM_SCORE

        return pacgum_pos, super_pacgum_pos, score

    def draw_pacgum(self, screen, pacgum_pos, super_pacgum_pos):
        for x, y in pacgum_pos:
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

            if (x, y) in super_pacgum_pos:
                pygame.draw.circle(
                    screen,
                    (255, 190, 40),
                    (center_x, center_y),
                    7
                )
            else:
                pygame.draw.circle(
                    screen,
                    (255, 230, 180),
                    (center_x, center_y),
                    3
                )

        for x, y in super_pacgum_pos:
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
                    (255, 190, 40),
                    (center_x, center_y),
                    7
                )
