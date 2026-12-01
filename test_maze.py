import pygame
import random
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


def draw_pacgum(
        pacgum_pos,
        super_pacgum_pos,
        screen: pygame.Surface,
    ) -> None:
    
    for x, y in pacgum_pos:
        center_x = MARGIN_X + x * CELL_SIZE + CELL_SIZE // 2
        center_y = MARGIN_Y + y * CELL_SIZE + CELL_SIZE // 2

        if (x, y) in super_pacgum_pos:
            pygame.draw.circle(
                screen, (255, 190, 40),
                (center_x, center_y), 7
            )
        else:
            pygame.draw.circle(
                screen, (255, 230, 180),
                (center_x, center_y), 3
            )


def pacgum_positions(maze):
    positions = pacgum_all_cells(maze)
    positions_2 = pacgum_remove_42(positions, maze)

    pacgum_pos = pacgum_remove_5percent(positions_2)
    super_pacgum_pos = pacgum_special(pacgum_pos, maze)

    return pacgum_pos, super_pacgum_pos


def pacgum_all_cells(maze):
    positions = []

    for y, row in enumerate(maze):
        for x, cell in enumerate(row):
            positions.append((x, y))
    return positions


def pacgum_remove_42(positions, maze):
    valid_positions = []

    for x, y in positions:
        if maze[y][x] != 15:
            valid_positions.append((x, y))
    return valid_positions


def pacgum_remove_5percent(positions):
    remove_count = int(len(positions) * 0.05)
    selected = random.sample(positions, remove_count)

    for position in selected:
        positions.remove(position)
    return positions


def pacgum_special(pacgum_pos, maze):
    top_left = []
    top_right = []
    bottom_left = []
    bottom_right = []

    height = len(maze)
    width = len(maze[0])
    half_width = width // 2
    half_height = height // 2

    for x, y in pacgum_pos:
        if x < half_width and y < half_height:
            top_left.append((x, y))
        elif x >= half_width and y < half_height:
            top_right.append((x, y))
        elif x < half_width and y >= half_height:
            bottom_left.append((x, y))
        else:
            bottom_right.append((x, y))

    rdom_tl = min(random.randint(1, 2), len(top_left))
    rdom_tr = min(random.randint(1, 2), len(top_right))
    rdom_bl = min(random.randint(1, 2), len(bottom_left))
    rdom_br = min(random.randint(1, 2), len(bottom_right))
    pick_tl = random.sample(top_left, rdom_tl)
    pick_tr = random.sample(top_right, rdom_tr)
    pick_bl = random.sample(bottom_left, rdom_bl)
    pick_br = random.sample(bottom_right, rdom_br)

    super_pacgum = pick_tl + pick_tr + pick_bl + pick_br
    return super_pacgum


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

    pacgum_pos, super_pacgum_pos = pacgum_positions(maze)

    print("Total Pacgum: ", len(pacgum_pos))
    print("Super Pacgum:", len(super_pacgum_pos))
    print("Super positions:", super_pacgum_pos)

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
        draw_pacgum(pacgum_pos, super_pacgum_pos, screen)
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
