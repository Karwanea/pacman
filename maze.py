from mazegenerator import MazeGenerator
import settings


class Maze:
    def __init__(self):
        self.generator = MazeGenerator(
            size=(settings.MAZE_COLS, settings.MAZE_ROWS),
            perfect=settings.MAZE_PERFECT,
            seed=settings.MAZE_SEED
        )

        self.maze = self.generator.maze
        self.entry = self.generator.maze_entry
        self.exit = self. generator.maze_exit
        self.pac_walls = self.pacman_walls()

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