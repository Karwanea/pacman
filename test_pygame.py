import pygame
import import_image


class GhostMouvement:

    def __init__(self, 
            # WINDOW_WIDTH, WINDOW_HEIGHT
            screen
    ):
        pygame.init()
        clock = pygame.time.Clock()
        self.screen = screen
        # self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.red_right_1 = pygame.transform.scale(import_image.img_red_right_1, (40, 40))
        self.red_right_2 = pygame.transform.scale(import_image.img_red_right_2, (40, 40))
        self.red_left_1 = pygame.transform.scale(import_image.img_red_left_1, (40, 40))
        self.red_left_2 = pygame.transform.scale(import_image.img_red_left_2, (40, 40))
        self.red_up_1 = pygame.transform.scale(import_image.img_red_up_1, (40, 40))
        self.red_up_2 = pygame.transform.scale(import_image.img_red_up_2, (40, 40))
        self.red_down_1 = pygame.transform.scale(import_image.img_red_down_1, (40, 40))
        self.red_down_2 = pygame.transform.scale(import_image.img_red_down_2, (40, 40))

        self.blue_right_1 = pygame.transform.scale(import_image.img_blue_right_1, (40, 40))
        self.blue_right_2 = pygame.transform.scale(import_image.img_blue_right_2, (40, 40))
        self.blue_left_1 = pygame.transform.scale(import_image.img_blue_left_1, (40, 40))
        self.blue_left_2 = pygame.transform.scale(import_image.img_blue_left_2, (40, 40))
        self.blue_up_1 = pygame.transform.scale(import_image.img_blue_up_1, (40, 40))
        self.blue_up_2 = pygame.transform.scale(import_image.img_blue_up_2, (40, 40))
        self.blue_down_1 = pygame.transform.scale(import_image.img_blue_down_1, (40, 40))
        self.blue_down_2 = pygame.transform.scale(import_image.img_blue_down_2, (40, 40))

        self.orange_right_1 = pygame.transform.scale(import_image.img_orange_right_1, (40, 40))
        self.orange_right_2 = pygame.transform.scale(import_image.img_orange_right_2, (40, 40))
        self.orange_left_1 = pygame.transform.scale(import_image.img_orange_left_1, (40, 40))
        self.orange_left_2 = pygame.transform.scale(import_image.img_orange_left_2, (40, 40))
        self.orange_up_1 = pygame.transform.scale(import_image.img_orange_up_1, (40, 40))
        self.orange_up_2 = pygame.transform.scale(import_image.img_orange_up_2, (40, 40))
        self.orange_down_1 = pygame.transform.scale(import_image.img_orange_down_1, (40, 40))
        self.orange_down_2 = pygame.transform.scale(import_image.img_orange_down_2, (40, 40))

        self.pink_right_1 = pygame.transform.scale(import_image.img_pink_right_1, (40, 40))
        self.pink_right_2 = pygame.transform.scale(import_image.img_pink_right_2, (40, 40))
        self.pink_left_1 = pygame.transform.scale(import_image.img_pink_left_1, (40, 40))
        self.pink_left_2 = pygame.transform.scale(import_image.img_pink_left_2, (40, 40))
        self.pink_up_1 = pygame.transform.scale(import_image.img_pink_up_1, (40, 40))
        self.pink_up_2 = pygame.transform.scale(import_image.img_pink_up_2, (40, 40))
        self.pink_down_1 = pygame.transform.scale(import_image.img_pink_down_1, (40, 40))
        self.pink_down_2 = pygame.transform.scale(import_image.img_pink_down_2, (40, 40))

        self.ghost_pos_red = pygame.Vector2(400, 400)
        self.ghost_pos_blue = pygame.Vector2(750, 400)
        self.ghost_pos_orange = pygame.Vector2(400, 750)
        self.ghost_pos_pink = pygame.Vector2(750, 750)

        self.dt = clock.tick(60) / 1000

        self.mouv_ghost_red = True
        self.mouv_ghost_blue = False
        self.mouv_ghost_orange = True
        self.mouv_ghost_pink = False

        self.anim_timer_ghost_red = 0
        self.anim_timer_ghost_blue = 0
        self.anim_timer_ghost_orange = 0
        self.anim_timer_ghost_pink = 0

    def switch_image(self, anim_timer_ghost, ghost_pos, mouv_ghost, version_1, version_2):
        if anim_timer_ghost >= 2.0:
            mouv_ghost = not mouv_ghost
            anim_timer_ghost -= 2.0
        # if ghost_pos == (0, 0):
        #     anim_timer_ghost = 0
        #     if not mouv_ghost:
        #         mouv_ghost = not mouv_ghost
        if mouv_ghost == True:
            self.screen.blit(version_1, (ghost_pos))
        if not mouv_ghost:
            self.screen.blit(version_2, (ghost_pos))
        return anim_timer_ghost, mouv_ghost


    def draw_ghost(self, red_direction, blue_direction, orange_direction, pink_direction):
        self.anim_timer_ghost_red += self.dt
        self.anim_timer_ghost_blue += self.dt
        self.anim_timer_ghost_orange += self.dt
        self.anim_timer_ghost_pink += self.dt
        if red_direction == (0, -1):
            way = "up"
            self.anim_timer_ghost_red, self.mouv_ghost_red = self.switch_image(self.anim_timer_ghost_red, self.ghost_pos_red, self.mouv_ghost_red, self.red_up_1, self.red_up_2)
        elif red_direction == (0, 1):
            way = "down"
            self.anim_timer_ghost_red, self.mouv_ghost_red = self.switch_image(self.anim_timer_ghost_red, self.ghost_pos_red, self.mouv_ghost_red, self.red_down_1, self.red_down_2)
        elif red_direction == (-1, 0):
            way = "left"
            self.anim_timer_ghost_red, self.mouv_ghost_red = self.switch_image(self.anim_timer_ghost_red, self.ghost_pos_red, self.mouv_ghost_red, self.red_left_1, self.red_left_2)
        elif red_direction == (1, 0):
            way = "right"
            self.anim_timer_ghost_red, self.mouv_ghost_red = self.switch_image(self.anim_timer_ghost_red, self.ghost_pos_red, self.mouv_ghost_red, self.red_right_1, self.red_right_2)


        if blue_direction == (0, -1):
            way = "up"
            self.anim_timer_ghost_blue, self.mouv_ghost_blue = self.switch_image(self.anim_timer_ghost_blue, self.ghost_pos_blue, self.mouv_ghost_blue, self.blue_up_1, self.blue_up_2)
        elif blue_direction == (0, 1):
            way = "down"
            self.anim_timer_ghost_blue, self.mouv_ghost_blue = self.switch_image(self.anim_timer_ghost_blue, self.ghost_pos_blue, self.mouv_ghost_blue, self.blue_down_1, self.blue_down_2)
        elif blue_direction == (-1, 0):
            way = "left"
            self.anim_timer_ghost_blue, self.mouv_ghost_blue = self.switch_image(self.anim_timer_ghost_blue, self.ghost_pos_blue, self.mouv_ghost_blue, self.blue_left_1, self.blue_left_2)
        elif blue_direction == (1, 0):
            way = "right"
            self.anim_timer_ghost_blue, self.mouv_ghost_blue = self.switch_image(self.anim_timer_ghost_blue, self.ghost_pos_blue, self.mouv_ghost_blue, self.blue_right_1, self.blue_right_2)

        
        if orange_direction == (0, -1):
            way = "up"
            self.anim_timer_ghost_orange, self.mouv_ghost_orange = self.switch_image(self.anim_timer_ghost_orange, self.ghost_pos_orange, self.mouv_ghost_orange, self.orange_up_1, self.orange_up_2)
        elif orange_direction == (0, 1):
            way = "down"
            self.anim_timer_ghost_orange, self.mouv_ghost_orange = self.switch_image(self.anim_timer_ghost_orange, self.ghost_pos_orange, self.mouv_ghost_orange, self.orange_down_1, self.orange_down_2)
        elif orange_direction == (-1, 0):
            way = "left"
            self.anim_timer_ghost_orange, self.mouv_ghost_orange = self.switch_image(self.anim_timer_ghost_orange, self.ghost_pos_orange, self.mouv_ghost_orange, self.orange_left_1, self.orange_left_2)
        elif orange_direction == (1, 0):
            way = "right"
            self.anim_timer_ghost_orange, self.mouv_ghost_orange = self.switch_image(self.anim_timer_ghost_orange, self.ghost_pos_orange, self.mouv_ghost_orange, self.orange_right_1, self.orange_right_2)
        
        
        if pink_direction == (0, -1):
            way = "up"
            self.anim_timer_ghost_pink, self.mouv_ghost_pink = self.switch_image(self.anim_timer_ghost_pink, self.ghost_pos_pink, self.mouv_ghost_pink, self.pink_up_1, self.pink_up_2)
        elif pink_direction == (0, 1):
            way = "down"
            self.anim_timer_ghost_pink, self.mouv_ghost_pink = self.switch_image(self.anim_timer_ghost_pink, self.ghost_pos_pink, self.mouv_ghost_pink, self.pink_down_1, self.pink_down_2)
        elif pink_direction == (-1, 0):
            way = "left"
            self.anim_timer_ghost_pink, self.mouv_ghost_pink = self.switch_image(self.anim_timer_ghost_pink, self.ghost_pos_pink, self.mouv_ghost_pink, self.pink_left_1, self.pink_left_2)
        elif pink_direction == (1, 0):
            way = "right"
            self.anim_timer_ghost_pink, self.mouv_ghost_pink = self.switch_image(self.anim_timer_ghost_pink, self.ghost_pos_pink, self.mouv_ghost_pink, self.pink_right_1, self.pink_right_2)

    # def test():
    #     red_direction = (0, -1)
    #     blue_direction = (0, 1)
    #     orange_direction = (-1, 0)
    #     pink_direction = (1, 0)
    #     draw_ghost()



# WINDOW_WIDTH = 1200
# WINDOW_HEIGHT = 1200

# MAZE_WIDTH = 800
# MAZE_HEIGHT = 800
red_direction = (0, -1)
# middle_x = screen.get_width() / 2
# middle_y = screen.get_height() / 2

# circle_pos = pygame.Vector2(middle_x, middle_y)

# rect_pos = pygame.Rect(200, 200, 800, 800)

# player_pos = pygame.Vector2(200, 200)

# ghost_pos_red = pygame.Vector2(400, 400)

# ghost_pos_blue = pygame.Vector2(750, 400)

# ghost_pos_orange = pygame.Vector2(400, 750)

# ghost_pos_pink = pygame.Vector2(750, 750)

# player_mouv = pygame.Vector2(1, 0)

# dt = clock.tick(60) / 1000

# pac_right = pygame.transform.rotate(test_pac, 0)

# pac_left = pygame.transform.rotate(test_pac, 180)

# pac_top = pygame.transform.rotate(test_pac, 90)

# pac_bottom = pygame.transform.rotate(test_pac, 270)

# direction_pac = {
#     "right": pac_right, "left": pac_left, "up": pac_top, "bottom": pac_bottom, "False": pac_ferme
# }

# way = "right"

# mouth_open = True

# mouv_ghost_red = True

# mouv_ghost_blue = False

# mouv_ghost_orange = True

# mouv_ghost_pink = False

# anim_timer = 0

# anim_timer_ghost_red = 0

# anim_timer_ghost_blue = 0

# anim_timer_ghost_orange = 0

# anim_timer_ghost_pink = 0

# score = 0

# time = 0

# def switch_image(anim_timer_ghost, ghost_pos, mouv_ghost, version_1, version_2):

#     if anim_timer_ghost >= 2.0:
#         mouv_ghost = not mouv_ghost
#         anim_timer_ghost -= 2.0
#     # if ghost_pos == (0, 0):
#     #     anim_timer_ghost = 0
#     #     if not mouv_ghost:
#     #         mouv_ghost = not mouv_ghost
#     if mouv_ghost == True:
#         screen.blit(version_1, (ghost_pos))
#     if not mouv_ghost:
#         screen.blit(version_2, (ghost_pos))
#     return anim_timer_ghost, mouv_ghost


# while running:
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False
#         if event.type == pygame.KEYDOWN:
#             if pygame.K_ESCAPE:
#                 running = False
    
    # font = pygame.font.Font(None, 20)

    # screen.fill("black")

    # pygame.draw.circle(screen, "red", circle_pos, 40)

    # pygame.draw.rect(screen, "red", rect_pos, 2)

    # score += dt

    # time += dt / 100

    # score_message = font.render(f"SCORE : {round(score)}", True, "white")

    # time_message = font.render(f"time : {time}", True, "white")
    
    # screen.blit(score_message, (200, 1100))

    # screen.blit(time_message, (400, 1100))
    
    # keys = pygame.key.get_pressed()
    # if keys[pygame.K_w]:
    #     player_mouv = (0, -1)
    #     way = "up"
    # if keys[pygame.K_s]:
    #     player_mouv = (0, 1)
    #     way = "bottom"
    # if keys[pygame.K_a]:
    #     player_mouv = (-1, 0)
    #     way = "left"
    # if keys[pygame.K_d]:
    #     player_mouv = (1, 0)
    #     way = "right"


    # target = player_pos + (pygame.Vector2(player_mouv) * 10 * dt)
    # real_target_x = max(203, min(target.x ,957))
    # real_target_y = max(203, min(target.y ,957))

    # real_mouv = pygame.Vector2(real_target_x, real_target_y)

    # if target.x != real_target_x or target.y != real_target_y:
    #     player_mouv = pygame.Vector2(0, 0)

    # player_pos = real_mouv

    # anim_timer += dt
    # if anim_timer >= 2.0:
    #     mouth_open = not mouth_open
    #     anim_timer -= 2.0
    # if player_mouv == (0, 0):
    #     anim_timer = 0
    #     if not mouth_open:
    #         mouth_open = not mouth_open
    # if mouth_open == True:
    #     screen.blit(direction_pac[way], (player_pos))
    # if not mouth_open:
    #     screen.blit(pac_ferme, (player_pos))

    # anim_timer_ghost_red += dt
    # anim_timer_ghost_blue += dt
    # anim_timer_ghost_orange += dt
    # anim_timer_ghost_pink += dt

    # anim_timer_ghost_red, mouv_ghost_red = switch_image(anim_timer_ghost_red, ghost_pos_red, mouv_ghost_red, red_right_1, red_right_2)
    # anim_timer_ghost_blue, mouv_ghost_blue = switch_image(anim_timer_ghost_blue, ghost_pos_blue, mouv_ghost_blue, blue_right_1, blue_right_2)
    # anim_timer_ghost_orange, mouv_ghost_orange = switch_image(anim_timer_ghost_orange, ghost_pos_orange, mouv_ghost_orange, orange_right_1, orange_right_2)
    # anim_timer_ghost_pink, mouv_ghost_pink = switch_image(anim_timer_ghost_pink, ghost_pos_pink, mouv_ghost_pink, pink_right_1, pink_right_2)


#     pygame.display.flip()

# pygame.quit()
