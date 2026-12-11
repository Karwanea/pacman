import pygame
import settings
from maze import Maze
from pac_gum import Pacgum
from player import Player
from ghost import GhostMouvement

# Colors
BACKGROUND = (10, 10, 20)


def main() -> None:
    """Initialize and run the maze visualization."""
    pygame.init()

    screen = pygame.display.set_mode(
        (settings.WINDOW_WIDTH, settings.WINDOW_HEIGHT)
    )
    pygame.display.set_caption("Pac-Man - Maze Test")

    clock = pygame.time.Clock()

    # Initialize maze
    maze_obj = Maze()
    maze = maze_obj.maze

    # Initialize pacgums
    pacgum_obj = Pacgum(maze)
    pacgum_pos, super_pacgum_pos = pacgum_obj.pacgum_positions()

    player = Player()
    ghost = GhostMouvement(screen)

    dt = clock.tick(settings.FPS) / 1000

    score = 0

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_d:
                    player.next_way = "east"
                elif event.key == pygame.K_a:
                    player.next_way = "west"
                elif event.key == pygame.K_w:
                    player.next_way = "north"
                elif event.key == pygame.K_s:
                    player.next_way = "south"

        screen.fill(BACKGROUND)

        player.move(maze_obj, dt)
        player.update_animation(dt)
        player_pos = (player.maze_x, player.maze_y)

        pacgum_pos, super_pacgum_pos, score = pacgum_obj.eat_pacgum(
            player_pos,
            pacgum_pos,
            super_pacgum_pos,
            score
        )

        maze_obj.draw_maze(screen)

        player.draw(screen)

        ghost.draw_ghost(
            (1, 0),
            (-1, 0),
            (1, 0),
            (-1, 0),
            False,
            dt
        )

        pacgum_obj.draw_pacgum(
            screen,
            pacgum_pos,
            super_pacgum_pos
        )

        pygame.display.flip()
        dt = clock.tick(settings.FPS) / 1000

    pygame.quit()


if __name__ == "__main__":
    main()