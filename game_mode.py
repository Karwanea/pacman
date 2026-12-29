import pygame
import settings


class GameMode:

    def __init__(self):
        self.super_mode = False
        self.super_mode_timer = 0
        self.cheat_mode = None
        self.flashing = False
        self.flash_timer = 0
        self.flash_interval = 0.15
        self.flash_white = False

    def check_collision(self, player, ghosts):
        # pygame.Rect(x, y, width, height)
        player_rect = pygame.Rect(
            player.player_x,
            player.player_y,
            settings.PLAYER_SIZE,
            settings.PLAYER_SIZE
        )

        for ghost in ghosts.values():
            if ghost["status"] == "eaten":
                continue
            ghost_rect = pygame.Rect(
                ghost["reference_pos"].x,
                ghost["reference_pos"].y,
                35,
                35
            )
            if player_rect.colliderect(ghost_rect):
                return ghost, True

        return None, False

    def handle_collision(self, ghost):
        # #Normal Mode
        # if not self.super_mode:
        #     return "player_hit", ghost
        # #Super_pacgum Mode
        # elif self.super_mode or self.cheat_mode:
        #     return "ghost_eaten", ghost
        if self.super_mode or self.cheat_mode:
            return "ghost_eaten", ghost
        else:
            return "player_hit", ghost

    def activate_super_mode(self, ghosts):
        self.super_mode = True
        self.super_mode_timer = settings.SUPER_MODE_DURATION

        for ghost in ghosts.values():
            if ghost["status"] != "eaten":
                ghost["status"] = "flee"

    def update_super_mode(self, dt, ghosts):
        if self.super_mode:
            self.super_mode_timer -= dt

            if self.super_mode_timer <= 0:
                self.super_mode = False
                self.super_mode_timer = 0
                self.flashing = False
                self.flash_timer = 0
                self.flash_white = False

                for ghost in ghosts.values():
                    if ghost["status"] == "flee":
                        ghost["status"] = "chase"
            elif self.super_mode_timer <= 2:
                self.flashing = True
                self.flash_timer += dt

                if self.flash_timer >= self.flash_interval:
                    self.flash_timer = 0
                    self.flash_white = not self.flash_white

            else:
                self.flashing = False
                self.flash_timer = 0
                self.flash_white = False

    def eat_ghost(self, ghost):
        if (
            ghost["status"] == "flee"
            or (self.cheat_mode and ghost["status"] == "chase")
        ):
            ghost["status"] = "eaten"
            ghost["respawn_timer"] = settings.GHOST_RESPAWN_DURATION
            return True
        return False

    def update_ghost_respawn(self, ghost, dt):
        if ghost["status"] == "eaten":
            ghost["respawn_timer"] -= dt

            if ghost["respawn_timer"] <= 0:
                ghost["maze_pos"] = ghost["spawn_pos"]
                ghost["direction"] = (0, 0)
                ghost["distance"] = 0

                spawn_x, spawn_y = ghost["spawn_pos"]
                offset = (settings.CELL_SIZE - 35) // 2
                ghost["reference_pos"] = pygame.Vector2(
                    settings.MARGIN_X + spawn_x * settings.CELL_SIZE + offset,
                    settings.MARGIN_Y + spawn_y * settings.CELL_SIZE + offset
                )
                ghost["status"] = "flee" if self.super_mode else "chase"
                ghost["respawn_timer"] = 0

    def all_ghosts_respawn(self, ghosts):
        for ghost in ghosts.values():
            ghost["maze_pos"] = ghost["spawn_pos"]
            ghost["direction"] = (0, 0)
            ghost["distance"] = 0

            spawn_x, spawn_y = ghost["spawn_pos"]
            offset = (settings.CELL_SIZE - 35) // 2
            ghost["reference_pos"] = pygame.Vector2(
                settings.MARGIN_X + spawn_x * settings.CELL_SIZE + offset,
                settings.MARGIN_Y + spawn_y * settings.CELL_SIZE + offset
            )
            ghost["status"] = "chase"

    def activate_cheat_mode(self):
        self.cheat_mode = True

    def deactivate_cheat_mode(self):
        self.cheat_mode = False
