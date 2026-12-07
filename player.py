import pygame
import import_image
import settings


class Player:
    def __init__(self):
        self.maze_x, self.maze_y = maze_entry

        self.player_x = (
            settings.MARGIN_X
            + self.maze_x * settings.CELL_SIZE
            + settings.CELL_SIZE // 2 - 18
        )

        self.player_y = (
            settings.MARGIN_Y
            + self.maze_y * settings.CELL_SIZE
            + settings.CELL_SIZE // 2 - 18
        )

        self.way = "east"
        self.next_way = "east"

        self.reference_pos = (self.player_x, self.player_y)

        self.player_image = pygame.transform.scale(
            import_image.img_pac_open,
            (settings.PLAYER_SIZE, settings.PLAYER_SIZE)
        )

        self.pac_closed = pygame.transform.scale(
            import_image.img_pac_close,
            (settings.PLAYER_SIZE, settings.PLAYER_SIZE)
        )

        self.direction_pac = {
            "east": pygame.transform.rotate(self.player_image, 0),
            "west": pygame.transform.rotate(self.player_image, 180),
            "north": pygame.transform.rotate(self.player_image, 90),
            "south": pygame.transform.rotate(self.player_image, 270)
        }

    def update_position(self, dt):
        distance = settings.PLAYER_SPEED * dt

        if self.way == "east":
            