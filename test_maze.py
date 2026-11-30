import pygame
from mazegenerator import MazeGenerator


# Window settings
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 1200
CELL_SIZE = 42

MARGIN_X = 175
MARGIN_Y = 130

# Colors
BACKGROUND = (10, 10, 20)
WALL_COLOR = (40, 100, 255)
ENTRY_COLOR = (0, 255, 100)
EXIT_COLOR = (255, 60, 60)


def draw_maze(screen: pygame.Surface, maze: list[list[int]]) -> None:
    """Draw the maze using the wall information of each cell."""
    for y, row in enumerate(maze):
        for x, walls in enumerate(row):
            x1 = MARGIN_X + x * CELL_SIZE
            y1 = MARGIN_Y + y * CELL_SIZE

            x2 = x1 + CELL_SIZE
            y2 = y1 + CELL_SIZE

            # North wall
            if walls & 1:
                pygame.draw.line(
                    screen, WALL_COLOR, (x1, y1), (x2, y1), 3
                )

            # East wall
            if walls & 2:
                pygame.draw.line(
                    screen, WALL_COLOR, (x2, y1), (x2, y2), 3
                )

            # South wall
            if walls & 4:
                pygame.draw.line(
                    screen, WALL_COLOR, (x1, y2), (x2, y2), 3
                )

            # West wall
            if walls & 8:
                pygame.draw.line(
                    screen, WALL_COLOR, (x1, y1), (x1, y2), 3
                )


def draw_marker(
    screen: pygame.Surface,
    position: tuple[int, int],
    color: tuple[int, int, int]
) -> None:
    """Draw a marker at a maze cell position."""
    x, y = position

    center_x = MARGIN_X + x * CELL_SIZE + CELL_SIZE // 2
    center_y = MARGIN_Y + y * CELL_SIZE + CELL_SIZE // 2

    pygame.draw.circle(
        screen, color, (center_x, center_y), 7
    )


def pacgum_positions(maze):
    positions = []

    for y, row in enumerate(maze):
        for x, cell in enumerate(row):
            positions.append((x, y))
    return positions

def main() -> None:
    """Initialize and run the maze visualization."""
    pygame.init()

    screen = pygame.display.set_mode(
        (WINDOW_WIDTH, WINDOW_HEIGHT)
    )
    pygame.display.set_caption("Pac-Man - Maze Test")

    clock = pygame.time.Clock()

    generator = MazeGenerator(
        size=(20, 20),
        perfect=False,
        seed=42
    )

    maze = generator.maze

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        screen.fill(BACKGROUND)

        draw_maze(screen, maze)

        draw_marker(
            screen, generator.maze_entry, ENTRY_COLOR
        )

        draw_marker(
            screen, generator.maze_exit, EXIT_COLOR
        )

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
