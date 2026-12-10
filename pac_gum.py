import pygame
import random
import settings


class Pacgum:
    def __init__(self, maze):
        self.maze = maze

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