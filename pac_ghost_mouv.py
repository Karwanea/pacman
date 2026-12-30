import pygame
import import_image
import settings


class GhostMouvement:

    def __init__(self, screen, cheat_mode):
        pygame.init()
        clock = pygame.time.Clock()
        self.screen = screen
        self.cheat_mode = cheat_mode
        self.red_right_1 = pygame.transform.scale(
            import_image.img_red_right_1,
            (40, 40)
        )
        self.red_right_2 = pygame.transform.scale(
            import_image.img_red_right_2,
            (40, 40)
        )
        self.red_left_1 = pygame.transform.scale(
            import_image.img_red_left_1,
            (40, 40)
        )
        self.red_left_2 = pygame.transform.scale(
            import_image.img_red_left_2,
            (40, 40)
        )
        self.red_up_1 = pygame.transform.scale(
            import_image.img_red_up_1,
            (40, 40)
        )
        self.red_up_2 = pygame.transform.scale(
            import_image.img_red_up_2,
            (40, 40)
        )
        self.red_down_1 = pygame.transform.scale(
            import_image.img_red_down_1,
            (40, 40)
        )
        self.red_down_2 = pygame.transform.scale(
            import_image.img_red_down_2,
            (40, 40)
        )

        self.blue_right_1 = pygame.transform.scale(
            import_image.img_blue_right_1,
            (40, 40)
        )
        self.blue_right_2 = pygame.transform.scale(
            import_image.img_blue_right_2,
            (40, 40)
        )
        self.blue_left_1 = pygame.transform.scale(
            import_image.img_blue_left_1,
            (40, 40)
        )
        self.blue_left_2 = pygame.transform.scale(
            import_image.img_blue_left_2,
            (40, 40)
        )
        self.blue_up_1 = pygame.transform.scale(
            import_image.img_blue_up_1,
            (40, 40)
        )
        self.blue_up_2 = pygame.transform.scale(
            import_image.img_blue_up_2,
            (40, 40)
        )
        self.blue_down_1 = pygame.transform.scale(
            import_image.img_blue_down_1,
            (40, 40)
        )
        self.blue_down_2 = pygame.transform.scale(
            import_image.img_blue_down_2,
            (40, 40)
        )

        self.orange_right_1 = pygame.transform.scale(
            import_image.img_orange_right_1,
            (40, 40)
        )
        self.orange_right_2 = pygame.transform.scale(
            import_image.img_orange_right_2,
            (40, 40)
        )
        self.orange_left_1 = pygame.transform.scale(
            import_image.img_orange_left_1,
            (40, 40)
        )
        self.orange_left_2 = pygame.transform.scale(
            import_image.img_orange_left_2,
            (40, 40)
        )
        self.orange_up_1 = pygame.transform.scale(
            import_image.img_orange_up_1,
            (40, 40)
        )
        self.orange_up_2 = pygame.transform.scale(
            import_image.img_orange_up_2,
            (40, 40)
        )
        self.orange_down_1 = pygame.transform.scale(
            import_image.img_orange_down_1,
            (40, 40)
        )
        self.orange_down_2 = pygame.transform.scale(
            import_image.img_orange_down_2,
            (40, 40)
        )

        self.pink_right_1 = pygame.transform.scale(
            import_image.img_pink_right_1,
            (40, 40)
        )
        self.pink_right_2 = pygame.transform.scale(
            import_image.img_pink_right_2,
            (40, 40)
        )
        self.pink_left_1 = pygame.transform.scale(
            import_image.img_pink_left_1,
            (40, 40)
        )
        self.pink_left_2 = pygame.transform.scale(
            import_image.img_pink_left_2,
            (40, 40)
        )
        self.pink_up_1 = pygame.transform.scale(
            import_image.img_pink_up_1,
            (40, 40)
        )
        self.pink_up_2 = pygame.transform.scale(
            import_image.img_pink_up_2,
            (40, 40)
        )
        self.pink_down_1 = pygame.transform.scale(
            import_image.img_pink_down_1,
            (40, 40)
        )
        self.pink_down_2 = pygame.transform.scale(
            import_image.img_pink_down_2,
            (40, 40)
        )

        self.ghost_pos_red = pygame.Vector2(400, 400)
        self.ghost_pos_blue = pygame.Vector2(750, 400)
        self.ghost_pos_orange = pygame.Vector2(400, 750)
        self.ghost_pos_pink = pygame.Vector2(750, 750)

        self.dt = clock.tick(60) / 1000

        self.speed = 100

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
            ghost_pos,
            mouv_ghost,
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
            pink_direction
    ):
        if self.cheat_mode.ghost_mode:
            red_direction = (0, 0)
            blue_direction = (0, 0)
            orange_direction = (0, 0)
            pink_direction = (0, 0)

        self.anim_timer_ghost_red += self.dt
        self.anim_timer_ghost_blue += self.dt
        self.anim_timer_ghost_orange += self.dt
        self.anim_timer_ghost_pink += self.dt

        if red_direction == (0, -1):
            self.anim_timer_ghost_red, self.mouv_ghost_red = (
                self.switch_image(
                    self.anim_timer_ghost_red,
                    self.ghost_pos_red,
                    self.mouv_ghost_red,
                    self.red_up_1,
                    self.red_up_2)
            )
        elif red_direction == (0, 1):
            self.anim_timer_ghost_red, self.mouv_ghost_red = (
                self.switch_image(
                    self.anim_timer_ghost_red,
                    self.ghost_pos_red,
                    self.mouv_ghost_red,
                    self.red_down_1,
                    self.red_down_2
                )
            )
        elif red_direction == (-1, 0):
            self.anim_timer_ghost_red, self.mouv_ghost_red = (
                self.switch_image(
                    self.anim_timer_ghost_red,
                    self.ghost_pos_red,
                    self.mouv_ghost_red,
                    self.red_left_1,
                    self.red_left_2
                )
            )
        elif red_direction == (1, 0):
            self.anim_timer_ghost_red, self.mouv_ghost_red = (
                self.switch_image(
                    self.anim_timer_ghost_red,
                    self.ghost_pos_red,
                    self.mouv_ghost_red,
                    self.red_right_1,
                    self.red_right_2
                )
            )
        elif red_direction == (0, 0):
            self.anim_timer_ghost_red, self.mouv_ghost_red = (
                self.switch_image(
                    self.anim_timer_ghost_red,
                    self.ghost_pos_red,
                    self.mouv_ghost_red,
                    self.red_up_1,
                    self.red_up_2
                )
            )

        if blue_direction == (0, -1):
            self.anim_timer_ghost_blue, self.mouv_ghost_blue = (
                self.switch_image(
                    self.anim_timer_ghost_blue,
                    self.ghost_pos_blue,
                    self.mouv_ghost_blue,
                    self.blue_up_1,
                    self.blue_up_2
                    )
            )
        elif blue_direction == (0, 1):
            self.anim_timer_ghost_blue, self.mouv_ghost_blue = (
                self.switch_image(
                    self.anim_timer_ghost_blue,
                    self.ghost_pos_blue,
                    self.mouv_ghost_blue,
                    self.blue_down_,
                    self.blue_down_2
                )
            )
        elif blue_direction == (-1, 0):
            self.anim_timer_ghost_blue, self.mouv_ghost_blue = (
                self.switch_image(
                    self.anim_timer_ghost_blue,
                    self.ghost_pos_blue,
                    self.mouv_ghost_blue,
                    self.blue_left_,
                    self.blue_left_2
                )
            )
        elif blue_direction == (1, 0):
            self.anim_timer_ghost_blue, self.mouv_ghost_blue = (
                self.switch_image(
                    self.anim_timer_ghost_blue,
                    self.ghost_pos_blue,
                    self.mouv_ghost_blue,
                    self.blue_right,
                    1, self.blue_right_2
                )
            )
        elif blue_direction == (0, 0):
            self.anim_timer_ghost_blue, self.mouv_ghost_blue = (
                self.switch_image(
                    self.anim_timer_ghost_blue,
                    self.ghost_pos_blue,
                    self.mouv_ghost_blue,
                    self.blue_up_1,
                    self.blue_up_2
                )
            )

        if orange_direction == (0, -1):
            self.anim_timer_ghost_orange, self.mouv_ghost_orange = (
                self.switch_image(
                    self.anim_timer_ghost_orange,
                    self.ghost_pos_orange,
                    self.mouv_ghost_orange,
                    self.orange_up_1,
                    self.orange_up_2
                )
            )
        elif orange_direction == (0, 1):
            self.anim_timer_ghost_orange, self.mouv_ghost_orange = (
                self.switch_image(
                    self.anim_timer_ghost_orange,
                    self.ghost_pos_orange,
                    self.mouv_ghost_orange,
                    self.orange_down_1,
                    self.orange_down_2
                )
            )
        elif orange_direction == (-1, 0):
            self.anim_timer_ghost_orange, self.mouv_ghost_orange = (
                self.switch_image(
                    self.anim_timer_ghost_orange,
                    self.ghost_pos_orange,
                    self.mouv_ghost_orange,
                    self.orange_left_1,
                    self.orange_left_2
                )
            )
        elif orange_direction == (1, 0):
            self.anim_timer_ghost_orange, self.mouv_ghost_orange = (
                self.switch_image(
                    self.anim_timer_ghost_orange,
                    self.ghost_pos_orange,
                    self.mouv_ghost_orange,
                    self.orange_right_1,
                    self.orange_right_2
                )
            )
        elif orange_direction == (0, 0):
            self.anim_timer_ghost_orange, self.mouv_ghost_orange = (
                self.switch_image(
                    self.anim_timer_ghost_orange,
                    self.ghost_pos_orange,
                    self.mouv_ghost_orange,
                    self.orange_up_1,
                    self.orange_up_2
                )
            )

        if pink_direction == (0, -1):
            self.anim_timer_ghost_pink, self.mouv_ghost_pink = (
                self.switch_image(
                    self.anim_timer_ghost_pink,
                    self.ghost_pos_pink,
                    self.mouv_ghost_pink,
                    self.pink_up_1,
                    self.pink_up_2
                )
            )
        elif pink_direction == (0, 1):
            self.anim_timer_ghost_pink, self.mouv_ghost_pink = (
                self.switch_image(
                    self.anim_timer_ghost_pink,
                    self.ghost_pos_pink,
                    self.mouv_ghost_pink,
                    self.pink_down_1,
                    self.pink_down_2
                )
            )
        elif pink_direction == (-1, 0):
            self.anim_timer_ghost_pink, self.mouv_ghost_pink = (
                self.switch_image(
                    self.anim_timer_ghost_pink,
                    self.ghost_pos_pink,
                    self.mouv_ghost_pink,
                    self.pink_left_1,
                    self.pink_left_2
                )
            )
        elif pink_direction == (1, 0):
            self.anim_timer_ghost_pink, self.mouv_ghost_pink = (
                self.switch_image(
                    self.anim_timer_ghost_pink,
                    self.ghost_pos_pink,
                    self.mouv_ghost_pink,
                    self.pink_right_1,
                    self.pink_right_2
                )
            )
        elif pink_direction == (0, 0):
            self.anim_timer_ghost_pink, self.mouv_ghost_pink = (
                self.switch_image(
                    self.anim_timer_ghost_pink,
                    self.ghost_pos_pink,
                    self.mouv_ghost_pink,
                    self.pink_up_1,
                    self.pink_up_2
                )
            )


class PacMan:
    def __init__(self, screen, cheat_mode, lifes):
        self.screen = screen
        # self.pause_state = pause_state
        self.save_direction = None
        clock = pygame.time.Clock()
        self.dt = clock.tick(60) / 1000
        self.anim_timer = 0
        self.pac_open = pygame.transform.scale(
            import_image.img_pac_open,
            (40, 40)
        )
        self.pac_close = pygame.transform.scale(
            import_image.img_pac_close,
            (40, 40)
        )
        self.player_pos = pygame.Vector2(200, 200)
        self.player_mouv = pygame.Vector2(1, 0)
        self.pac_right = pygame.transform.rotate(self.pac_open, 0)
        self.pac_left = pygame.transform.rotate(self.pac_open, 180)
        self.pac_top = pygame.transform.rotate(self.pac_open, 90)
        self.pac_bottom = pygame.transform.rotate(self.pac_open, 270)
        self.do_not_mouv = None
        self.mouth_open = True
        self.cheat_mode = cheat_mode
        self.lifes = lifes
        self.speed = 100
        self.direction_pac = {
            "right": self.pac_right,
            "left": self.pac_left,
            "up": self.pac_top,
            "bottom": self.pac_bottom,
            "False": self.pac_close
        }
        self.way = "right"

    def handle_events(self, pause_state):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w] and not pause_state:
            self.player_mouv = (0, -1)
            self.way = "up"
        if keys[pygame.K_s] and not pause_state:
            self.player_mouv = (0, 1)
            self.way = "bottom"
        if keys[pygame.K_a] and not pause_state:
            self.player_mouv = (-1, 0)
            self.way = "left"
        if keys[pygame.K_d] and not pause_state:
            self.player_mouv = (1, 0)
            self.way = "right"
        return self.player_mouv

    def pacman_nouvement(self, pause_state):
        self.handle_events(pause_state)
        if self.cheat_mode.pacman_mode:
            self.speed = 200
        elif not self.cheat_mode.pacman_mode:
            self.speed = 100

        if self.lifes >= 1:
            target = self.player_pos + (
                pygame.Vector2(self.player_mouv)
                * self.speed
                * self.dt
            )
            real_target_x = max(203, min(target.x, 957))
            real_target_y = max(203, min(target.y, 957))

            real_mouv = pygame.Vector2(real_target_x, real_target_y)

            if target.x != real_target_x or target.y != real_target_y:
                self.player_mouv = pygame.Vector2(0, 0)

            self.anim_timer += self.dt
            if self.anim_timer >= 0.2:
                self.mouth_open = not self.mouth_open
                self.anim_timer -= 0.2
            if self.player_mouv == (0, 0):
                self.anim_timer = 0
                if not self.mouth_open:
                    self.mouth_open = not self.mouth_open

            if not pause_state:
                self.player_pos = real_mouv
                if self.mouth_open:
                    self.screen.blit(
                        self.direction_pac[self.way],
                        (self.player_pos)
                    )
                if not self.mouth_open:
                    self.screen.blit(
                        self.pac_close,
                        (self.player_pos)
                    )
            if pause_state:
                if self.mouth_open:
                    self.screen.blit(
                        self.direction_pac[self.way],
                        (self.player_pos)
                    )
                if not self.mouth_open:
                    self.screen.blit(
                        self.pac_close,
                        (self.player_pos)
                    )


class CheatMode:
    def __init__(self):
        self.ghost_mode = False
        self.pacman_mode = False
        self.level_mode = 0
        self.cheat_pressed = False
        self.minus_level = False
        self.plus_level = False
        self.cheat_mode = False

    def handle_events(self, event):
        if event.type == pygame.KEYDOWN:
            # if event.key in (pygame.K_KP_MINUS, pygame.K_MINUS):
            #     if settings.ACTUAL_LEVEL > 1:
            #         settings.ACTUAL_LEVEL -= 1

            # elif event.key in (pygame.K_KP_PLUS, pygame.K_PLUS):
            #     if settings.ACTUAL_LEVEL < 10:
            #         settings.ACTUAL_LEVEL += 1
            if not self.minus_level and event.key == pygame.K_KP_MINUS:
                self.minus_level = True
                if settings.ACTUAL_LEVEL >= 2:
                    settings.ACTUAL_LEVEL = settings.ACTUAL_LEVEL - 1
                self.minus_level = False
            if not self.plus_level and event.key == pygame.K_KP_PLUS:
                self.plus_level = True
                if settings.ACTUAL_LEVEL <= 9:
                    settings.ACTUAL_LEVEL = settings.ACTUAL_LEVEL + 1
                self.plus_level = False
            if not self.cheat_pressed and event.key == pygame.K_KP_ENTER:
                self.cheat_pressed = True
            elif self.cheat_pressed and event.key == pygame.K_KP_PERIOD:
                self.cheat_pressed = False

    def cheat_activate(self):
        # self.handle_events()
        # if self.minus_level == True:
        #     # self.level_mode = -1
        # elif self.plus_level == True:
        #     # self.level_mode = 1
        if self.cheat_pressed:
            self.cheat_mode = True
            # self.ghost_mode = True
            # self.pacman_mode = True
            settings.PLAYER_SPEED = 300
            settings.GHOST_SPEED = 0
        elif not self.cheat_pressed:
            self.cheat_mode = False
            # self.ghost_mode = False
            # self.pacman_mode = False
            settings.PLAYER_SPEED = 140
            settings.GHOST_SPEED = 100
        # return self.level_mode, self.ghost_mode, self.pacman_mode
        return self.cheat_mode


class FirstMaze:
    def __init__(self, screen):
        self.screen = screen
        # self.pause_state = pause_state
        self.lifes = 3
        self.cheat_mode = CheatMode()
        self.pacman = PacMan(self.screen, self.cheat_mode, self.lifes)
        self.ghost_mouvement = GhostMouvement(self.screen, self.cheat_mode)
        self.MAZE_WIDTH = 800
        self.MAZE_HEIGHT = 800
        self.middle_x = self.screen.get_width() / 2
        self.middle_y = self.screen.get_height() / 2
        self.circle_pos = pygame.Vector2(self.middle_x, self.middle_y)
        self.rect_pos = pygame.Rect(200, 200, 800, 800)
        self.screen.fill("black")

    def maze_limite(self, pause_state):
        pygame.draw.circle(self.screen, "red", self.circle_pos, 40)
        pygame.draw.rect(self.screen, "red", self.rect_pos, 2)
# self.level_mode, self.ghost_mode, self.pacman_mode
# = self.cheat_mode.cheat_activate()
        self.cheat_mode.cheat_activate()
        red_direction = (0, -1)
        blue_direction = (0, 1)
        orange_direction = (-1, 0)
        pink_direction = (1, 0)
        self.ghost_mouvement.draw_ghost(
            red_direction,
            blue_direction,
            orange_direction,
            pink_direction,
            pause_state
        )
        self.pacman.pacman_nouvement(pause_state)
