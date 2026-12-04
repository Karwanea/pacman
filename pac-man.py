import pygame
from pygame import Surface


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



class Playgame:
    def __init__(self,
                    width, height
    ):
        pygame.init()
        self.lenght_user = 10
        self.text_write = ""
        self.keyboard_actif = False
        self.too_many_caractere = False
        self.width = width
        self.height = height
        self.middle_y = self.height // 2
        self.middle_x = self.width // 2
        self.rect_middle_x = self.middle_x - 200
        self.rect_middle_y = self.middle_y - 40
        font_enter_text = pygame.font.Font(None, 50)
        self.enter_text = font_enter_text.render("enter your username:", True, "grey")
        self.enter_text_pos= self.enter_text.get_rect(center=(self.middle_x, self.middle_y - 100))
        self.rect_enter_user = pygame.Rect(self.rect_middle_x, self.rect_middle_y, 400, 80)
        self.start_line = ()
        self.end_line = 
        self.finished = False
        self.ticks = pygame.time.get_ticks()


    def handle_events(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                self.text_write = self.text_write[:-1]
            elif event.unicode.isalpha() and self.keyboard_actif and not self.too_many_caractere:
                self.text_write += event.unicode
            elif event.unicode.isalnum() and self.keyboard_actif and not self.too_many_caractere:
                self.text_write += event.unicode
            elif event.key == pygame.K_SPACE and self.keyboard_actif and not self.too_many_caractere:
                self.text_write += event.key
            if len(self.text_write) == self.lenght_user:
                self.too_many_caractere = True

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                mouse_x, mouse_y = event.pos
                if self.rect_enter_user.left <= mouse_x <= self.rect_enter_user.right and self.rect_enter_user.top <= mouse_y <= self.rect_enter_user.bottom:
                    self.keyboard_actif = True
                else: 
                    self.keyboard_actif = False


    def draw_play_game(self, screen):
        pygame.draw.rect(screen, "grey", self.rect_enter_user, 1)
        screen.blit(self.enter_text, self.enter_text_pos)
        if self.keyboard_actif == True:
            font = pygame.font.Font(None, 50)
            self.text_write_font = font.render(self.text_write, True, "grey")
            self.text_write_pos = self.text_write_font.get_rect(center=(self.middle_x, self.middle_y))
            screen.blit(self.text_write_font, self.text_write_pos)
            if self.ticks >= 0.2:
                pygame.draw.line(screen, "grey", self.rect_enter_user.left, self.rect_enter_user.right, 1)

            
                


class Game:
    def __init__(self,
            WINDOW_WIDTH, WINDOW_HEIGHT
            
    ):

        pygame.init()
        self.width = WINDOW_WIDTH
        self.height = WINDOW_HEIGHT
        self.playgame = None
        self.username = ""
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = "menu_screen"
        font = pygame.font.Font(None, 150)
        self.title_pacman = font.render("PAC-MAN", True, "yellow")
        self.title_score = font.render("HIGH SCORES", True, "yellow")
        self.middle_y = WINDOW_HEIGHT // 2
        self.middle_x = WINDOW_WIDTH // 2
        self.title_pacman_pos = self.title_pacman.get_rect(center=(self.middle_x, self.middle_y - 300))
        self.title_score_pos = self.title_score.get_rect(center=(self.middle_x, self.middle_y - 300))
        self.play_button = Button("PLAY GAME", (self.middle_x, 600))
        self.score_button = Button("HIGH SCORES", (self.middle_x, 800))


    def draw_menu(self):
        self.screen.fill("black")
        self.screen.blit(self.title_pacman, self.title_pacman_pos)
        self.score_button.draw(self.screen)
        self.play_button.draw(self.screen)


    def draw_high_score(self):
        self.screen.fill("black")
        self.screen.blit(self.title_score, self.title_score_pos)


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
                if self.state == "user_input" and event.key == pygame.K_ESCAPE:
                    self.state = "menu_screen"


            if self.state == "menu_screen":
                if self.play_button.is_clicked(event):
                    self.playgame = Playgame(self.width, self.height)
                    self.state = "user_input"
                elif self.score_button.is_clicked(event):
                    self.state = "high_score_screen"

            if self.state == "user_input":
                self.playgame.handle_events(event)
                if self.playgame.finished:
                    self.username = self.playgame.text_write
                    self.state = "play_game_screen"




    def run(self) -> None:
        while self.running:
            self.handle_events()
            self.screen.fill("black")
            if self.state == "menu_screen":
                self.draw_menu()
            elif self.state == "high_score_screen":
                self.draw_high_score()
            elif self.state == "user_input":
                self.playgame.draw_play_game(self.screen)
            pygame.display.flip()
            self.clock.tick(60)
        pygame.quit()



if __name__ == "__main__":
    game = Game(1200, 1200)
    game.run()