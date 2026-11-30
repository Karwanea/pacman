import pygame
from pygame import Surface


# WINDOW_WIDTH = 1200
# WINDOW_HEIGHT = 1200

# MAZE_WIDTH = 800
# MAZE_HEIGHT = 800

# pygame.init()
# screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
# clock = pygame.time.Clock()
# running = True

# font_title = pygame.font.Font(None, 150)

# font_little_subtitle = pygame.font.Font(None, 60)

# font_big_subtitle = pygame.font.Font(None, 100)

# title_pacman = font_title.render("PAC-MAN", True, "yellow")

# title_high_score = font_title.render("HIGH SCORES", True, "yellow")

# playgame_v1_subtitle = font_little_subtitle.render("PLAY GAME", True, "white")

# high_score_v1_subtitle = font_little_subtitle.render("HIGH SCORES", True, "white")

# playgame_v2_subtitle = font_big_subtitle.render("PLAY GAME", True, "white")

# high_score_v2_subtitle = font_big_subtitle.render("HIGH SCORES", True, "white")

# pacman_pos = title_pacman.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 4))

# high_score_pos = title_high_score.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 4))

# pos_play_game = playgame_v1_subtitle.get_rect(center=(600, 600))

# pos_play_game_v2 = playgame_v2_subtitle.get_rect(center=(600, 600))

# pos_high_score = high_score_v1_subtitle.get_rect(center=(600, 800))

# pos_high_score_v2 = high_score_v2_subtitle.get_rect(center=(600, 800))



# def high_score_screen():
#     screen.fill("black")

#     screen.blit(title_high_score, high_score_pos)



# def menu_screen():
#     screen.fill("black")
    
#     screen.blit(title_pacman, pacman_pos)
#     mouse_x, mouse_y = pygame.mouse.get_pos()

#     if pos_play_game.left <= mouse_x <= pos_play_game.right and pos_play_game.top <= mouse_y <= pos_play_game.bottom:
#             screen.blit(playgame_v2_subtitle, pos_play_game_v2)
#     else:
#         screen.blit(playgame_v1_subtitle, pos_play_game)

#     if pos_high_score.left <= mouse_x <= pos_high_score.right and pos_high_score.top <= mouse_y <= pos_high_score.bottom:
#             screen.blit(high_score_v2_subtitle, pos_high_score_v2)
#     else:
#         screen.blit(high_score_v1_subtitle, pos_high_score)

# def play_game_screen():
#     screen.fill("black")



# def create_window():
#     running = True
#     screen = "menu_screen"

#     while running:
#         screen
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 running = False
#             if event.type == pygame.KEYDOWN:
#                 if screen == "menu_screen" and event.key == pygame.K_ESCAPE:
#                     running = False
#                 if screen == "high_score_screen" and event.key == pygame.K_ESCAPE:
#                     screen = "menu_screen"
            
#             if event.type == pygame.MOUSEBUTTONDOWN:
#                 if event.button == 1:
#                     clic_x, clic_y = event.pos
#                     if screen == "menu_screen" and pos_high_score.left <= clic_x <= pos_high_score.right and pos_high_score.top <= clic_y <= pos_high_score.bottom:
#                         screen = "high_score_screen"
#                     if screen == "menu_screen" and pos_play_game.left <= clic_x <= pos_play_game.right and pos_play_game.top <= clic_y <= pos_play_game.bottom:
#                         screen = "play_game_screen"
                    
#         if screen == "menu_screen":
#             menu_screen()
#         elif screen == "high_score_screen":
#             high_score_screen()
#         elif screen == "play_game_screen":
#             play_game_screen(screen) 

#         pygame.display.flip()
#     pygame.quit()



class Button:
    def __init__(
            self, text, center, size = 60, big_size = 100
            ):

        font = pygame.font.Font(None, size)
        big_font = pygame.font.Font(None, big_size)
        self.little_text = font.render(text, True, "white")
        self.big_text = big_font.render(text, True, "white")
        self.little_text_pos= self.little_text.get_rect(center=(center))
        self.big_text_pos = self.big_text.get_rect(center=(center))


    def is_hovered(self, pos):
        mouse_x, mouse_y = pos
        if self.little_text_pos.left <= mouse_x <= self.little_text_pos.right and self.little_text_pos.top <= mouse_y <= self.little_text_pos.bottom:
            return True
        else:
            return False


    def is_clicked(self, event: pygame.event.Event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if self.is_hovered(event.pos):
                    return True
        return False


    def draw(self, screen: pygame.Surface):
        pos_mouse = pygame.mouse.get_pos()
        if self.is_hovered(pos_mouse):
            screen.blit(self.big_text, self.big_text_pos)
        else:
            screen.blit(self.little_text, self.little_text_pos)


class Game:
    def __init__(self,
            WINDOW_WIDTH, WINDOW_HEIGHT, center, text
            
    ):

        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = "menu_screen"
        font = pygame.font.Font(None, 150)
        self.text = text
        self.title_pacman = font.render("PAC-MAN", True, "white")
        self.title_score = font.render("HIGH SCORES", True, "white")
        self.middle_y = WINDOW_HEIGHT // 2
        self.middle_x = WINDOW_WIDTH // 2
        self.title_pacman_pos = self.title_pacman.get_rect(center=(self.middle_x, self.middle_y))
        self.title_score_pos = self.title_score.get_rect(center=(self.middle_x, self.middle_y))
        self.play_button = "play_game_screen"
        self.score_button = "high_score_screen"

    def draw_menu(self):
        self.screen.fill("black")
        self.text = "PAC-MAN"
        self.screen.blit(self.title, self.title_pos)
    
        Button.draw()


    def draw_high_score(self):
        self.screen.fill("black")
        self.text = "HIGH SCORE"
        self.screen.blit(self.title, self.title_pos)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if self.state == "menu_screen" and event.key == pygame.K_ESCAPE:
                    self.running = False
                if self.state == "high_score_screen" and event.key == pygame.K_ESCAPE:
                    self.state = "menu_screen"
                if self.state == "play_game_screen" and event.key == pygame.K_ESCAPE:
                    self.state = "menu_screen"


        if self.state == "menu_screen":
            self.draw_menu()
        elif self.state == "high_score_screen":
            self.draw_high_score()
        # elif self.state == "play_game_screen":
        #     self.draw_play_game



if __name__ == "__main__":
