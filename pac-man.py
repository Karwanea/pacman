import pygame
from pygame import surface

WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 1200

MAZE_WIDTH = 800
MAZE_HEIGHT = 800

pygame.init()
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = pygame.time.Clock()
running = True

font_title = pygame.font.Font(None, 150)

font_little_subtitle = pygame.font.Font(None, 60)

font_big_subtitle = pygame.font.Font(None, 100)

title_pacman = font_title.render("PAC-MAN", True, "yellow")

title_high_score = font_title.render("HIGH SCORES", True, "yellow")

playgame_v1_subtitle = font_little_subtitle.render("PLAY GAME", True, "white")

high_score_v1_subtitle = font_little_subtitle.render("HIGH SCORES", True, "white")

playgame_v2_subtitle = font_big_subtitle.render("PLAY GAME", True, "white")

high_score_v2_subtitle = font_big_subtitle.render("HIGH SCORES", True, "white")

pacman_pos = title_pacman.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 4))

high_score_pos = title_high_score.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 4))

pos_play_game = playgame_v1_subtitle.get_rect(center=(600, 600))

pos_play_game_v2 = playgame_v2_subtitle.get_rect(center=(600, 600))

pos_high_score = high_score_v1_subtitle.get_rect(center=(600, 800))

pos_high_score_v2 = high_score_v2_subtitle.get_rect(center=(600, 800))

def high_score_screen():
    screen.fill("black")

    screen.blit(title_high_score, high_score_pos)



def menu_screen():
    screen.fill("black")
    
    screen.blit(title_pacman, pacman_pos)
    mouse_x, mouse_y = pygame.mouse.get_pos()

    if pos_play_game.left <= mouse_x <= pos_play_game.right and pos_play_game.top <= mouse_y <= pos_play_game.bottom:
            screen.blit(playgame_v2_subtitle, pos_play_game_v2)
    else:
        screen.blit(playgame_v1_subtitle, pos_play_game)

    if pos_high_score.left <= mouse_x <= pos_high_score.right and pos_high_score.top <= mouse_y <= pos_high_score.bottom:
            screen.blit(high_score_v2_subtitle, pos_high_score_v2)
    else:
        screen.blit(high_score_v1_subtitle, pos_high_score)


def create_window():
    running = True
    menu_screen()
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    clic_x, clic_y = event.pos
                    if pos_high_score.left <= clic_x <= pos_high_score.right and pos_high_score.top <= clic_y <= pos_high_score.bottom:
                        high_score_screen()


        # screen.fill("black")

        # screen.blit(title_pacman, pacman_pos)
        # mouse_x, mouse_y = pygame.mouse.get_pos()

        # if pos_play_game.left <= mouse_x <= pos_play_game.right and pos_play_game.top <= mouse_y <= pos_play_game.bottom:
        #         screen.blit(playgame_v2_subtitle, pos_play_game_v2)
        # else:
        #     screen.blit(playgame_v1_subtitle, pos_play_game)

        # if pos_high_score.left <= mouse_x <= pos_high_score.right and pos_high_score.top <= mouse_y <= pos_high_score.bottom:
        #         screen.blit(high_score_v2_subtitle, pos_high_score_v2)
        # else:
        #     screen.blit(high_score_v1_subtitle, pos_high_score)


        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    create_window()


