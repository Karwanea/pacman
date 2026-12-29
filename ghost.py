import pygame
import import_image
import settings
from collections import deque


class GhostMouvement:

    def __init__(self, screen, cheat_mode=None):
        pygame.init()
        self.screen = screen
        self.cheat_mode = cheat_mode
        # self.pause_state = pause_state
        self.red_right_1 = pygame.transform.scale(
            import_image.img_red_right_1,
            (35, 35)
        )
        self.red_right_2 = pygame.transform.scale(
            import_image.img_red_right_2,
            (35, 35)
        )
        self.red_left_1 = pygame.transform.scale(
            import_image.img_red_left_1,
            (35, 35)
        )
        self.red_left_2 = pygame.transform.scale(
            import_image.img_red_left_2,
            (35, 35)
        )
        self.red_up_1 = pygame.transform.scale(
            import_image.img_red_up_1,
            (35, 35)
        )
        self.red_up_2 = pygame.transform.scale(
            import_image.img_red_up_2,
            (35, 35)
        )
        self.red_down_1 = pygame.transform.scale(
            import_image.img_red_down_1,
            (35, 35)
        )
        self.red_down_2 = pygame.transform.scale(
            import_image.img_red_down_2,
            (35, 35)
        )

        self.blue_right_1 = pygame.transform.scale(
            import_image.img_blue_right_1,
            (35, 35)
        )
        self.blue_right_2 = pygame.transform.scale(
            import_image.img_blue_right_2,
            (35, 35)
        )
        self.blue_left_1 = pygame.transform.scale(
            import_image.img_blue_left_1,
            (35, 35)
        )
        self.blue_left_2 = pygame.transform.scale(
            import_image.img_blue_left_2,
            (35, 35)
        )
        self.blue_up_1 = pygame.transform.scale(
            import_image.img_blue_up_1,
            (35, 35)
        )
        self.blue_up_2 = pygame.transform.scale(
            import_image.img_blue_up_2,
            (35, 35)
        )
        self.blue_down_1 = pygame.transform.scale(
            import_image.img_blue_down_1,
            (35, 35)
        )
        self.blue_down_2 = pygame.transform.scale(
            import_image.img_blue_down_2,
            (35, 35)
        )

        self.orange_right_1 = pygame.transform.scale(
            import_image.img_orange_right_1,
            (35, 35)
        )
        self.orange_right_2 = pygame.transform.scale(
            import_image.img_orange_right_2,
            (35, 35)
        )
        self.orange_left_1 = pygame.transform.scale(
            import_image.img_orange_left_1,
            (35, 35)
        )
        self.orange_left_2 = pygame.transform.scale(
            import_image.img_orange_left_2,
            (35, 35)
        )
        self.orange_up_1 = pygame.transform.scale(
            import_image.img_orange_up_1,
            (35, 35)
        )
        self.orange_up_2 = pygame.transform.scale(
            import_image.img_orange_up_2,
            (35, 35)
        )
        self.orange_down_1 = pygame.transform.scale(
            import_image.img_orange_down_1,
            (35, 35)
        )
        self.orange_down_2 = pygame.transform.scale(
            import_image.img_orange_down_2,
            (35, 35)
        )

        self.pink_right_1 = pygame.transform.scale(
            import_image.img_pink_right_1,
            (35, 35)
            )
        self.pink_right_2 = pygame.transform.scale(
            import_image.img_pink_right_2,
            (35, 35)
            )
        self.pink_left_1 = pygame.transform.scale(
            import_image.img_pink_left_1,
            (35, 35)
        )
        self.pink_left_2 = pygame.transform.scale(
            import_image.img_pink_left_2,
            (35, 35)
        )
        self.pink_up_1 = pygame.transform.scale(
            import_image.img_pink_up_1,
            (35, 35)
        )
        self.pink_up_2 = pygame.transform.scale(
            import_image.img_pink_up_2,
            (35, 35)
        )
        self.pink_down_1 = pygame.transform.scale(
            import_image.img_pink_down_1,
            (35, 35)
        )
        self.pink_down_2 = pygame.transform.scale(
            import_image.img_pink_down_2,
            (35, 35)
        )

        self.panic_right_1 = pygame.transform.scale(
            import_image.img_panic_right_1,
            (35, 35)
        )
        self.panic_right_2 = pygame.transform.scale(
            import_image.img_panic_right_2,
            (35, 35)
        )
        self.panic_left_1 = pygame.transform.scale(
            import_image.img_panic_left_1,
            (35, 35)
        )
        self.panic_left_2 = pygame.transform.scale(
            import_image.img_panic_left_2,
            (35, 35)
        )
        self.panic_up_1 = pygame.transform.scale(
            import_image.img_panic_up_1,
            (35, 35)
        )
        self.panic_up_2 = pygame.transform.scale(
            import_image.img_panic_up_2,
            (35, 35)
        )
        self.panic_down_1 = pygame.transform.scale(
            import_image.img_panic_down_1,
            (35, 35)
        )
        self.panic_down_2 = pygame.transform.scale(
            import_image.img_panic_down_2,
            (35, 35)
        )

        self.panic_white_right_1 = pygame.transform.scale(
            import_image.img_panic_white_right_1,
            (35, 35)
        )
        self.panic_white_right_2 = pygame.transform.scale(
            import_image.img_panic_white_right_2,
            (35, 35)
        )
        self.panic_white_left_1 = pygame.transform.scale(
            import_image.img_panic_white_left_1,
            (35, 35)
        )
        self.panic_white_left_2 = pygame.transform.scale(
            import_image.img_panic_white_left_2,
            (35, 35)
        )
        self.panic_white_up_1 = pygame.transform.scale(
            import_image.img_panic_white_up_1,
            (35, 35)
        )
        self.panic_white_up_2 = pygame.transform.scale(
            import_image.img_panic_white_up_2,
            (35, 35)
        )
        self.panic_white_down_1 = pygame.transform.scale(
            import_image.img_panic_white_down_1,
            (35, 35)
        )
        self.panic_white_down_2 = pygame.transform.scale(
            import_image.img_panic_white_down_2,
            (35, 35)
        )

        offset = (settings.CELL_SIZE - 35) // 2

        self.ghosts = {
            "red": {
                "maze_pos": (0, 0),
                "spawn_pos": (0, 0),
                "direction": (0, 0),
                "distance": 0,
                "reference_pos": pygame.Vector2(
                    settings.MARGIN_X + offset,
                    settings.MARGIN_Y + offset
                ),
                "status": "chase",
                "respawn_timer": 0
            },
            "blue": {
                "maze_pos": (settings.MAZE_COLS - 1, 0),
                "spawn_pos": (settings.MAZE_COLS - 1, 0),
                "direction": (0, 0),
                "distance": 0,
                "reference_pos": pygame.Vector2(
                    settings.MARGIN_X
                    + (settings.MAZE_COLS - 1)
                    * settings.CELL_SIZE
                    + offset,
                    settings.MARGIN_Y
                    + offset
                ),
                "status": "chase",
                "respawn_timer": 0
            },
            "orange": {
                "maze_pos": (0, settings.MAZE_ROWS - 1),
                "spawn_pos": (0, settings.MAZE_ROWS - 1),
                "direction": (0, 0),
                "distance": 0,
                "reference_pos": pygame.Vector2(
                    settings.MARGIN_X + offset,
                    settings.MARGIN_Y + (settings.MAZE_ROWS - 1)
                    * settings.CELL_SIZE
                    + offset
                ),
                "status": "chase",
                "respawn_timer": 0
            },
            "pink": {
                "maze_pos": (
                    settings.MAZE_COLS - 1,
                    settings.MAZE_ROWS - 1
                ),
                "spawn_pos": (
                                    settings.MAZE_COLS - 1,
                                    settings.MAZE_ROWS - 1
                                ),
                "direction": (0, 0),
                "distance": 0,
                "reference_pos": pygame.Vector2(
                    settings.MARGIN_X
                    + (settings.MAZE_COLS - 1)
                    * settings.CELL_SIZE + offset,
                    settings.MARGIN_Y
                    + (settings.MAZE_ROWS - 1)
                    * settings.CELL_SIZE
                    + offset
                ),
                "status": "chase",
                "respawn_timer": 0
            }
        }

        self.speed = settings.GHOST_SPEED

        self.mouv_ghost_red = True
        self.mouv_ghost_blue = False
        self.mouv_ghost_orange = True
        self.mouv_ghost_pink = False

        self.anim_timer_ghost_red = 0
        self.anim_timer_ghost_blue = 0
        self.anim_timer_ghost_orange = 0
        self.anim_timer_ghost_pink = 0

    def switch_image(
        self,
        anim_timer_ghost,
        ghost_pos, mouv_ghost,
        version_1,
        version_2
    ):
        if anim_timer_ghost >= 0.2:
            mouv_ghost = not mouv_ghost
            anim_timer_ghost -= 0.2
        if mouv_ghost:
            self.screen.blit(version_1, (ghost_pos))
        if not mouv_ghost:
            self.screen.blit(version_2, (ghost_pos))
        return anim_timer_ghost, mouv_ghost

    def draw_ghost(
        self,
        red_direction,
        blue_direction,
        orange_direction,
        pink_direction,
        pause_state,
        dt,
        flashing,
        flash_white
    ):

        if self.cheat_mode is not None and self.cheat_mode.ghost_mode:
            red_direction = (0, 0)
            blue_direction = (0, 0)
            orange_direction = (0, 0)
            pink_direction = (0, 0)

        if self.ghosts["red"]["status"] == "eaten":
            red_direction = None

        if self.ghosts["blue"]["status"] == "eaten":
            blue_direction = None

        if self.ghosts["orange"]["status"] == "eaten":
            orange_direction = None

        if self.ghosts["pink"]["status"] == "eaten":
            pink_direction = None

        self.anim_timer_ghost_red += dt
        self.anim_timer_ghost_blue += dt
        self.anim_timer_ghost_orange += dt
        self.anim_timer_ghost_pink += dt

        if self.ghosts["red"]["status"] == "flee":
            if red_direction == (0, -1):
                if flashing and flash_white:
                    image_1 = self.panic_white_up_1
                    image_2 = self.panic_white_up_2
                else:
                    image_1 = self.panic_up_1
                    image_2 = self.panic_up_2

                self.anim_timer_ghost_red, self.mouv_ghost_red = (
                    self.switch_image(
                        self.anim_timer_ghost_red,
                        self.ghosts["red"]["reference_pos"],
                        self.mouv_ghost_red,
                        image_1,
                        image_2
                    )
                )

            elif red_direction == (0, 1):
                if flashing and flash_white:
                    image_1 = self.panic_white_down_1
                    image_2 = self.panic_white_down_2
                else:
                    image_1 = self.panic_down_1
                    image_2 = self.panic_down_2

                self.anim_timer_ghost_red, self.mouv_ghost_red = (
                    self.switch_image(
                        self.anim_timer_ghost_red,
                        self.ghosts["red"]["reference_pos"],
                        self.mouv_ghost_red,
                        image_1,
                        image_2
                    )
                )

            elif red_direction == (-1, 0):
                if flashing and flash_white:
                    image_1 = self.panic_white_left_1
                    image_2 = self.panic_white_left_2
                else:
                    image_1 = self.panic_left_1
                    image_2 = self.panic_left_2

                self.anim_timer_ghost_red, self.mouv_ghost_red = (
                    self.switch_image(
                        self.anim_timer_ghost_red,
                        self.ghosts["red"]["reference_pos"],
                        self.mouv_ghost_red,
                        image_1,
                        image_2
                    )
                )

            elif red_direction == (1, 0):
                if flashing and flash_white:
                    image_1 = self.panic_white_right_1
                    image_2 = self.panic_white_right_2
                else:
                    image_1 = self.panic_right_1
                    image_2 = self.panic_right_2

                self.anim_timer_ghost_red, self.mouv_ghost_red = (
                    self.switch_image(
                        self.anim_timer_ghost_red,
                        self.ghosts["red"]["reference_pos"],
                        self.mouv_ghost_red,
                        image_1,
                        image_2
                    )
                )

            elif red_direction == (0, 0):
                if flashing and flash_white:
                    image_1 = self.panic_white_up_1
                    image_2 = self.panic_white_up_2
                else:
                    image_1 = self.panic_up_1
                    image_2 = self.panic_up_2

                self.anim_timer_ghost_red, self.mouv_ghost_red = (
                    self.switch_image(
                        self.anim_timer_ghost_red,
                        self.ghosts["red"]["reference_pos"],
                        self.mouv_ghost_red,
                        image_1,
                        image_2
                    )
                )

        else:
            if red_direction == (0, -1):
                self.anim_timer_ghost_red, self.mouv_ghost_red = (
                    self.switch_image(
                        self.anim_timer_ghost_red,
                        self.ghosts["red"]["reference_pos"],
                        self.mouv_ghost_red,
                        self.red_up_1,
                        self.red_up_2
                    )
                )
            elif red_direction == (0, 1):
                self.anim_timer_ghost_red, self.mouv_ghost_red = (
                    self.switch_image(
                        self.anim_timer_ghost_red,
                        self.ghosts["red"]["reference_pos"],
                        self.mouv_ghost_red,
                        self.red_down_1,
                        self.red_down_2
                    )
                )
            elif red_direction == (-1, 0):
                self.anim_timer_ghost_red, self.mouv_ghost_red = (
                    self.switch_image(
                        self.anim_timer_ghost_red,
                        self.ghosts["red"]["reference_pos"],
                        self.mouv_ghost_red,
                        self.red_left_1,
                        self.red_left_2
                    )
                )
            elif red_direction == (1, 0):
                self.anim_timer_ghost_red, self.mouv_ghost_red = (
                    self.switch_image(
                        self.anim_timer_ghost_red,
                        self.ghosts["red"]["reference_pos"],
                        self.mouv_ghost_red,
                        self.red_right_1,
                        self.red_right_2
                    )
                )
            elif red_direction == (0, 0):
                self.anim_timer_ghost_red, self.mouv_ghost_red = (
                    self.switch_image(
                        self.anim_timer_ghost_red,
                        self.ghosts["red"]["reference_pos"],
                        self.mouv_ghost_red,
                        self.red_up_1,
                        self.red_up_2
                    )
                )

        if self.ghosts["blue"]["status"] == "flee":
            if blue_direction == (0, -1):
                if flashing and flash_white:
                    image_1 = self.panic_white_up_1
                    image_2 = self.panic_white_up_2
                else:
                    image_1 = self.panic_up_1
                    image_2 = self.panic_up_2

                self.anim_timer_ghost_blue, self.mouv_ghost_blue = (
                    self.switch_image(
                        self.anim_timer_ghost_blue,
                        self.ghosts["blue"]["reference_pos"],
                        self.mouv_ghost_blue,
                        image_1,
                        image_2
                    )
                )

            elif blue_direction == (0, 1):
                if flashing and flash_white:
                    image_1 = self.panic_white_down_1
                    image_2 = self.panic_white_down_2
                else:
                    image_1 = self.panic_down_1
                    image_2 = self.panic_down_2

                self.anim_timer_ghost_blue, self.mouv_ghost_blue = (
                    self.switch_image(
                        self.anim_timer_ghost_blue,
                        self.ghosts["blue"]["reference_pos"],
                        self.mouv_ghost_blue,
                        image_1,
                        image_2
                    )
                )

            elif blue_direction == (-1, 0):
                if flashing and flash_white:
                    image_1 = self.panic_white_left_1
                    image_2 = self.panic_white_left_2
                else:
                    image_1 = self.panic_left_1
                    image_2 = self.panic_left_2

                self.anim_timer_ghost_blue, self.mouv_ghost_blue = (
                    self.switch_image(
                        self.anim_timer_ghost_blue,
                        self.ghosts["blue"]["reference_pos"],
                        self.mouv_ghost_blue,
                        image_1,
                        image_2
                    )
                )

            elif blue_direction == (1, 0):
                if flashing and flash_white:
                    image_1 = self.panic_white_right_1
                    image_2 = self.panic_white_right_2
                else:
                    image_1 = self.panic_right_1
                    image_2 = self.panic_right_2

                self.anim_timer_ghost_blue, self.mouv_ghost_blue = (
                    self.switch_image(
                        self.anim_timer_ghost_blue,
                        self.ghosts["blue"]["reference_pos"],
                        self.mouv_ghost_blue,
                        image_1,
                        image_2
                    )
                )

            elif blue_direction == (0, 0):
                if flashing and flash_white:
                    image_1 = self.panic_white_up_1
                    image_2 = self.panic_white_up_2
                else:
                    image_1 = self.panic_up_1
                    image_2 = self.panic_up_2

                self.anim_timer_ghost_blue, self.mouv_ghost_blue = (
                    self.switch_image(
                        self.anim_timer_ghost_blue,
                        self.ghosts["blue"]["reference_pos"],
                        self.mouv_ghost_blue,
                        image_1,
                        image_2
                    )
                )
        else:
            if blue_direction == (0, -1):
                self.anim_timer_ghost_blue, self.mouv_ghost_blue = (
                    self.switch_image(
                        self.anim_timer_ghost_blue,
                        self.ghosts["blue"]["reference_pos"],
                        self.mouv_ghost_blue, self.blue_up_1,
                        self.blue_up_2
                    )
                )
            elif blue_direction == (0, 1):
                self.anim_timer_ghost_blue, self.mouv_ghost_blue = (
                    self.switch_image(
                        self.anim_timer_ghost_blue,
                        self.ghosts["blue"]["reference_pos"],
                        self.mouv_ghost_blue,
                        self.blue_down_1,
                        self.blue_down_2
                    )
                )
            elif blue_direction == (-1, 0):
                self.anim_timer_ghost_blue, self.mouv_ghost_blue = (
                    self.switch_image(
                        self.anim_timer_ghost_blue,
                        self.ghosts["blue"]["reference_pos"],
                        self.mouv_ghost_blue,
                        self.blue_left_1,
                        self.blue_left_2
                    )
                )
            elif blue_direction == (1, 0):
                self.anim_timer_ghost_blue, self.mouv_ghost_blue = (
                    self.switch_image(
                        self.anim_timer_ghost_blue,
                        self.ghosts["blue"]["reference_pos"],
                        self.mouv_ghost_blue,
                        self.blue_right_1,
                        self.blue_right_2
                    )
                )
            elif blue_direction == (0, 0):
                self.anim_timer_ghost_blue, self.mouv_ghost_blue = (
                    self.switch_image(
                        self.anim_timer_ghost_blue,
                        self.ghosts["blue"]["reference_pos"],
                        self.mouv_ghost_blue,
                        self.blue_up_1,
                        self.blue_up_2
                    )
                )

        if self.ghosts["orange"]["status"] == "flee":
            if orange_direction == (0, -1):
                if flashing and flash_white:
                    image_1 = self.panic_white_up_1
                    image_2 = self.panic_white_up_2
                else:
                    image_1 = self.panic_up_1
                    image_2 = self.panic_up_2

                self.anim_timer_ghost_orange, self.mouv_ghost_orange = (
                    self.switch_image(
                        self.anim_timer_ghost_orange,
                        self.ghosts["orange"]["reference_pos"],
                        self.mouv_ghost_orange,
                        image_1,
                        image_2
                    )
                )
            elif orange_direction == (0, 1):
                if flashing and flash_white:
                    image_1 = self.panic_white_down_1
                    image_2 = self.panic_white_down_2
                else:
                    image_1 = self.panic_down_1
                    image_2 = self.panic_down_2

                self.anim_timer_ghost_orange, self.mouv_ghost_orange = (
                    self.switch_image(
                        self.anim_timer_ghost_orange,
                        self.ghosts["orange"]["reference_pos"],
                        self.mouv_ghost_orange,
                        image_1,
                        image_2
                    )
                )
            elif orange_direction == (-1, 0):
                if flashing and flash_white:
                    image_1 = self.panic_white_left_1
                    image_2 = self.panic_white_left_2
                else:
                    image_1 = self.panic_left_1
                    image_2 = self.panic_left_2

                self.anim_timer_ghost_orange, self.mouv_ghost_orange = (
                    self.switch_image(
                        self.anim_timer_ghost_orange,
                        self.ghosts["orange"]["reference_pos"],
                        self.mouv_ghost_orange,
                        image_1,
                        image_2
                    )
                )

            elif orange_direction == (1, 0):
                if flashing and flash_white:
                    image_1 = self.panic_white_right_1
                    image_2 = self.panic_white_right_2
                else:
                    image_1 = self.panic_right_1
                    image_2 = self.panic_right_2

                self.anim_timer_ghost_orange, self.mouv_ghost_orange = (
                    self.switch_image(
                        self.anim_timer_ghost_orange,
                        self.ghosts["orange"]["reference_pos"],
                        self.mouv_ghost_orange,
                        image_1,
                        image_2
                    )
                )

            elif orange_direction == (0, 0):
                if flashing and flash_white:
                    image_1 = self.panic_white_up_1
                    image_2 = self.panic_white_up_2
                else:
                    image_1 = self.panic_up_1
                    image_2 = self.panic_up_2

                self.anim_timer_ghost_orange, self.mouv_ghost_orange = (
                    self.switch_image(
                        self.anim_timer_ghost_orange,
                        self.ghosts["orange"]["reference_pos"],
                        self.mouv_ghost_orange,
                        image_1,
                        image_2
                    )
                )
        else:
            if orange_direction == (0, -1):
                self.anim_timer_ghost_orange, self.mouv_ghost_orange = (
                    self.switch_image(
                        self.anim_timer_ghost_orange,
                        self.ghosts["orange"]["reference_pos"],
                        self.mouv_ghost_orange,
                        self.orange_up_1,
                        self.orange_up_2
                    )
                )
            elif orange_direction == (0, 1):
                self.anim_timer_ghost_orange, self.mouv_ghost_orange = (
                    self.switch_image(
                        self.anim_timer_ghost_orange,
                        self.ghosts["orange"]["reference_pos"],
                        self.mouv_ghost_orange,
                        self.orange_down_1,
                        self.orange_down_2
                    )
                )
            elif orange_direction == (-1, 0):
                self.anim_timer_ghost_orange, self.mouv_ghost_orange = (
                    self.switch_image(
                        self.anim_timer_ghost_orange,
                        self.ghosts["orange"]["reference_pos"],
                        self.mouv_ghost_orange,
                        self.orange_left_1,
                        self.orange_left_2
                    )
                )
            elif orange_direction == (1, 0):
                self.anim_timer_ghost_orange, self.mouv_ghost_orange = (
                    self.switch_image(
                        self.anim_timer_ghost_orange,
                        self.ghosts["orange"]["reference_pos"],
                        self.mouv_ghost_orange,
                        self.orange_right_1,
                        self.orange_right_2
                    )
                )
            elif orange_direction == (0, 0):
                self.anim_timer_ghost_orange, self.mouv_ghost_orange = (
                    self.switch_image(
                        self.anim_timer_ghost_orange,
                        self.ghosts["orange"]["reference_pos"],
                        self.mouv_ghost_orange,
                        self.orange_up_1,
                        self.orange_up_2
                    )
                )

        if self.ghosts["pink"]["status"] == "flee":
            if pink_direction == (0, -1):
                if flashing and flash_white:
                    image_1 = self.panic_white_up_1
                    image_2 = self.panic_white_up_2
                else:
                    image_1 = self.panic_up_1
                    image_2 = self.panic_up_2

                self.anim_timer_ghost_pink, self.mouv_ghost_pink = (
                    self.switch_image(
                        self.anim_timer_ghost_pink,
                        self.ghosts["pink"]["reference_pos"],
                        self.mouv_ghost_pink,
                        image_1,
                        image_2
                    )
                )

            elif pink_direction == (0, 1):
                if flashing and flash_white:
                    image_1 = self.panic_white_down_1
                    image_2 = self.panic_white_down_2
                else:
                    image_1 = self.panic_down_1
                    image_2 = self.panic_down_2

                self.anim_timer_ghost_pink, self.mouv_ghost_pink = (
                    self.switch_image(
                        self.anim_timer_ghost_pink,
                        self.ghosts["pink"]["reference_pos"],
                        self.mouv_ghost_pink,
                        image_1,
                        image_2
                    )
                )

            elif pink_direction == (-1, 0):
                if flashing and flash_white:
                    image_1 = self.panic_white_left_1
                    image_2 = self.panic_white_left_2
                else:
                    image_1 = self.panic_left_1
                    image_2 = self.panic_left_2

                self.anim_timer_ghost_pink, self.mouv_ghost_pink = (
                    self.switch_image(
                        self.anim_timer_ghost_pink,
                        self.ghosts["pink"]["reference_pos"],
                        self.mouv_ghost_pink,
                        image_1,
                        image_2
                    )
                )

            elif pink_direction == (1, 0):
                if flashing and flash_white:
                    image_1 = self.panic_white_right_1
                    image_2 = self.panic_white_right_2
                else:
                    image_1 = self.panic_right_1
                    image_2 = self.panic_right_2

                self.anim_timer_ghost_pink, self.mouv_ghost_pink = (
                    self.switch_image(
                        self.anim_timer_ghost_pink,
                        self.ghosts["pink"]["reference_pos"],
                        self.mouv_ghost_pink,
                        image_1,
                        image_2
                    )
                )

            elif pink_direction == (0, 0):
                if flashing and flash_white:
                    image_1 = self.panic_white_up_1
                    image_2 = self.panic_white_up_2
                else:
                    image_1 = self.panic_up_1
                    image_2 = self.panic_up_2

                self.anim_timer_ghost_pink, self.mouv_ghost_pink = (
                    self.switch_image(
                        self.anim_timer_ghost_pink,
                        self.ghosts["pink"]["reference_pos"],
                        self.mouv_ghost_pink,
                        image_1,
                        image_2
                    )
                )
        else:
            if pink_direction == (0, -1):
                self.anim_timer_ghost_pink, self.mouv_ghost_pink = (
                    self.switch_image(
                        self.anim_timer_ghost_pink,
                        self.ghosts["pink"]["reference_pos"],
                        self.mouv_ghost_pink,
                        self.pink_up_1,
                        self.pink_up_2
                    )
                )
            elif pink_direction == (0, 1):
                self.anim_timer_ghost_pink, self.mouv_ghost_pink = (
                    self.switch_image(
                        self.anim_timer_ghost_pink,
                        self.ghosts["pink"]["reference_pos"],
                        self.mouv_ghost_pink, self.pink_down_1,
                        self.pink_down_2
                    )
                )
            elif pink_direction == (-1, 0):
                self.anim_timer_ghost_pink, self.mouv_ghost_pink = (
                    self.switch_image(
                        self.anim_timer_ghost_pink,
                        self.ghosts["pink"]["reference_pos"],
                        self.mouv_ghost_pink, self.pink_left_1,
                        self.pink_left_2
                    )
                )
            elif pink_direction == (1, 0):
                self.anim_timer_ghost_pink, self.mouv_ghost_pink = (
                    self.switch_image(
                        self.anim_timer_ghost_pink,
                        self.ghosts["pink"]["reference_pos"],
                        self.mouv_ghost_pink, self.pink_right_1,
                        self.pink_right_2
                    )
                )
            elif pink_direction == (0, 0):
                self.anim_timer_ghost_pink, self.mouv_ghost_pink = (
                    self.switch_image(
                        self.anim_timer_ghost_pink,
                        self.ghosts["pink"]["reference_pos"],
                        self.mouv_ghost_pink, self.pink_up_1,
                        self.pink_up_2
                    )
                )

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
                if next_pos not in visited and maze.can_we_move(
                    current[0],
                    current[1],
                    direction_name
                ):
                    visited.add(next_pos)
                    came_from[next_pos] = current
                    queue.append(next_pos)

        return None

    def get_next_direction(self, path):

        if not path or len(path) < 2:
            return None

        now_pos = path[0]
        next_pos = path[1]

        dx = next_pos[0] - now_pos[0]
        dy = next_pos[1] - now_pos[1]

        if dx == 0 and dy == 0:
            return None
        return (dx, dy)

    def check_wall(self, maze_pos, positions: tuple[int, int], maze):
        if positions is None or positions == (0, 0):
            return False

        directions = {
                (0, -1): "north",
                (0, 1): "south",
                (-1, 0): "west",
                (1, 0): "east"
        }
        direction_name = directions[positions]

        if maze.can_we_move(maze_pos[0], maze_pos[1], direction_name):
            return True

        return False

    def move_ghost(self, ghost, direction, dt):
        if direction is None or direction == (0, 0):
            return False
        now_pos = ghost["reference_pos"]
        x_old = now_pos[0]
        y_old = now_pos[1]

        dx = direction[0]
        dy = direction[1]

        movement = settings.GHOST_SPEED * dt

        remaining_distance = settings.CELL_SIZE - ghost["distance"]
        actual_movement = min(movement, remaining_distance)

        x_new = x_old + dx * actual_movement
        y_new = y_old + dy * actual_movement

        now_pos.x = x_new
        now_pos.y = y_new

        ghost["distance"] += actual_movement

        if ghost["distance"] >= settings.CELL_SIZE:
            ghost["distance"] = 0
            current_x, current_y = ghost["maze_pos"]

            ghost["maze_pos"] = (
                current_x + dx,
                current_y + dy
            )

            current_x, current_y = ghost["maze_pos"]

            offset = (settings.CELL_SIZE - 35) // 2

            next_x = (
                settings.MARGIN_X
                + current_x
                * settings.CELL_SIZE
                + offset
            )

            next_y = (
                settings.MARGIN_Y
                + current_y
                * settings.CELL_SIZE
                + offset
            )
            now_pos.x = next_x
            now_pos.y = next_y

            return True

        return False

    def update_ghost(self, ghost, player_pos, maze, dt):
        if ghost["status"] == "eaten":
            return

        ghost_pos = ghost["maze_pos"]

        if ghost["distance"] != 0:
            self.move_ghost(ghost, ghost["direction"], dt)
            return

        if ghost["status"] == "flee":
            direction = self.find_flee_direction(ghost, player_pos, maze)
        else:
            path = self.find_path(ghost_pos, player_pos, maze)
            direction = self.get_next_direction(path)

        if direction is None:
            return

        if not self.check_wall(ghost_pos, direction, maze):
            return

        ghost["direction"] = direction
        self.move_ghost(ghost, ghost["direction"], dt)

    def create_distance_map(self, player_pos, maze):
        queue = deque()
        distances = {}

        queue.append(player_pos)
        distances[player_pos] = 0

        directions = {
            (0, -1): "north",
            (0, 1): "south",
            (-1, 0): "west",
            (1, 0): "east"
        }

        while queue:
            current = queue.popleft()

            for direction, direction_name in directions.items():
                next_x = current[0] + direction[0]
                next_y = current[1] + direction[1]
                next_pos = (next_x, next_y)

                if next_pos not in distances:
                    if maze.can_we_move(
                        current[0],
                        current[1],
                        direction_name
                    ):
                        distances[next_pos] = distances[current] + 1
                        queue.append(next_pos)
        return distances

    def find_flee_direction(self, ghost, player_pos, maze):
        if ghost["status"] == "eaten":
            return None

        ghost_pos = ghost["maze_pos"]
        mapping_distance = self.create_distance_map(player_pos, maze)

        directions = {
            (0, -1): "north",
            (0, 1): "south",
            (-1, 0): "west",
            (1, 0): "east"
        }

        max_distance = -1
        best_direction = None

        for direction, direction_name in directions.items():
            next_x = ghost_pos[0] + direction[0]
            next_y = ghost_pos[1] + direction[1]
            next_pos = (next_x, next_y)
            if not self.check_wall(ghost_pos, direction, maze):
                continue
            if next_pos not in mapping_distance:
                continue
            candidate_distance = mapping_distance[next_pos]

            if candidate_distance > max_distance:
                max_distance = candidate_distance
                best_direction = direction

            elif candidate_distance == max_distance:
                if direction == ghost["direction"]:
                    best_direction = direction

        return best_direction
