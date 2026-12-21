import pygame
import import_image
import settings


class Player:
    def __init__(self, player, pacman_mode):
        self.maze_x = settings.MAZE_COLS // 2 - 1
        self.maze_y = settings.MAZE_ROWS // 2 - 1
        self.animation_timer = 0
        self.animation_delay = 0.15
        self.mouth_open = True
        self.pacman_mode = pacman_mode
        if self.pacman_mode == True:
            settings.PLAYER_SPEED += 15
        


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

        self.spawn_x = self.player_x
        self.spawn_y = self.player_y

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
        self.player = player

    def handle_events(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_d:
                self.next_way = "east"
            elif event.key == pygame.K_a:
                self.next_way = "west"
            elif event.key == pygame.K_w:
                self.next_way = "north"
            elif event.key == pygame.K_s:
                self.next_way = "south"
            # keys = pygame.key.get_pressed()
            # if self.minus_level == False and keys[pygame.K_KP_MINUS]:
            #     self.minus_level = True
            # if self.plus_level == False and keys[pygame.K_KP_PLUS]:
            #     self.plus_level = True
            # if self.cheat_pressed == False and keys[pygame.K_KP_ENTER]:
            #     self.cheat_pressed = True
            # elif self.cheat_pressed == True and keys[pygame.K_KP_PERIOD]:
            #     self.cheat_pressed = False



    def update_position(self, dt):
        distance = settings.PLAYER_SPEED * dt

        if self.way == "east":
            self.player_x += distance
        elif self.way == "west":
            self.player_x -= distance
        elif self.way == "south":
            self.player_y += distance
        elif self.way == "north":
            self.player_y -= distance

    def move(self, maze, dt):
        if self.reverse_direction(self.way, self.next_way):
            if maze.can_we_move(self.maze_x, self.maze_y, self.next_way):
                self.way = self.next_way
        if self.way == "east":
            distance = self.player_x - self.reference_pos[0]
        elif self.way == "west":
            distance = self.reference_pos[0] - self.player_x
        elif self.way == "south":
            distance = self.player_y - self.reference_pos[1]
        elif self.way == "north":
            distance = self.reference_pos[1] - self.player_y
        else:
            distance = 0

        if distance >= settings.CELL_SIZE:

            if self.way == "east":
                self.maze_x += 1
                self.player_x = self.reference_pos[0] + settings.CELL_SIZE
                self.reference_pos = (self.player_x, self.reference_pos[1])

            elif self.way == "west":
                self.maze_x -= 1
                self.player_x = self.reference_pos[0] - settings.CELL_SIZE
                self.reference_pos = (self.player_x, self.reference_pos[1])

            elif self.way == "south":
                self.maze_y += 1
                self.player_y = self.reference_pos[1] + settings.CELL_SIZE
                self.reference_pos = (self.reference_pos[0], self.player_y)

            elif self.way == "north":
                self.maze_y -= 1
                self.player_y = self.reference_pos[1] - settings.CELL_SIZE
                self.reference_pos = (self.reference_pos[0], self.player_y)

            if maze.can_we_move(self.maze_x, self.maze_y, self.next_way):
                self.way = self.next_way

        if maze.can_we_move(self.maze_x, self.maze_y, self.way):
            self.update_position(dt)

        elif maze.can_we_move(self.maze_x, self.maze_y, self.next_way):
            self.way = self.next_way
            self.update_position(dt)

    def update_animation(self, dt):
        self.animation_timer += dt

        if self.animation_timer >= self.animation_delay:
            self.mouth_open = not self.mouth_open
            self.animation_timer -= self.animation_delay

    def draw(self, screen):
        if self.mouth_open:
            image = self.direction_pac[self.way]
        else:
            image = self.pac_closed

        screen.blit(image, (self.player_x, self.player_y))

    def reverse_direction(self, current_way, next_way):
        reverse_directions = {
            "east": "west",
            "west": "east",
            "north": "south",
            "south": "north"
        }

        return reverse_directions[current_way] == next_way

    def respawn_pac(self):
        self.player_x = self.spawn_x
        self.player_y = self.spawn_y
        self.maze_x = settings.MAZE_COLS // 2 - 1
        self.maze_y = settings.MAZE_ROWS // 2 - 1
        self.reference_pos = (self.player_x, self.player_y)