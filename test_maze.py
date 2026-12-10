import pygame
import random
import import_image
import settings
from mazegenerator import MazeGenerator
from maze import Maze
from pac_gum import Pacgum


# Colors
BACKGROUND = (10, 10, 20)
WALL_COLOR = (40, 100, 255)
ENTRY_COLOR = (0, 255, 100)
EXIT_COLOR = (255, 60, 60)


def draw_maze(screen: pygame.Surface, maze: list[list[int]]) -> None:
    """Draw the maze using the wall information of each cell."""
    for y, row in enumerate(maze):
        for x, walls in enumerate(row):
            x1 = settings.MARGIN_X + x * settings.CELL_SIZE
            y1 = settings.MARGIN_Y + y * settings.CELL_SIZE

            x2 = x1 + settings.CELL_SIZE
            y2 = y1 + settings.CELL_SIZE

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

    center_x = settings.MARGIN_X + x * settings.CELL_SIZE + settings.CELL_SIZE // 2
    center_y = settings.MARGIN_Y + y * settings.CELL_SIZE + settings.CELL_SIZE // 2

    pygame.draw.circle(
        screen, color, (center_x, center_y), 7
    )


def draw_pacgum(
        pacgum_pos,
        super_pacgum_pos,
        screen: pygame.Surface,
    ) -> None:
    
    for x, y in pacgum_pos:
        center_x = settings.MARGIN_X + x * settings.CELL_SIZE + settings.CELL_SIZE // 2
        center_y = settings.MARGIN_Y + y * settings.CELL_SIZE + settings.CELL_SIZE // 2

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


def eat_pacgum(player_pos, pacgum_pos, super_pacgum_pos, score):
    if player_pos in pacgum_pos:
        pacgum_pos.remove(player_pos)
        score += settings.PACGUM_SCORE

        if player_pos in super_pacgum_pos:
            super_pacgum_pos.remove(player_pos)
            score += settings.SUPER_PACGUM_BONUS

    return pacgum_pos, super_pacgum_pos, score



def info_walls(maze, player_x, player_y):
    walls = maze[player_y][player_x]

    north = bool(walls & 1)
    east = bool(walls & 2)
    south = bool(walls & 4)
    west = bool(walls & 8)

    return north, east, south, west


def pacman_walls(maze):
    pac_walls = {}

    for y, row in enumerate(maze):
        for x, walls in enumerate(row):
            pac_walls[(x, y)] = info_walls(maze, x, y)

    return pac_walls


def can_we_move(pac_walls, player_x, player_y, direction):
    current_walls = pac_walls[(player_x, player_y)]
    if direction == "east":
        if player_x < settings.MAZE_COLS - 1:
            next_walls = pac_walls[(player_x + 1, player_y)]
            if current_walls[1] == False and next_walls[3] == False:
                return True

    if direction == "west":
        if player_x > 0:
            next_walls = pac_walls[(player_x - 1, player_y)]
            if current_walls[3] == False and next_walls[1] == False:
                return True

    if direction == "south":
        if player_y < settings.MAZE_ROWS - 1:
            next_walls = pac_walls[(player_x, player_y + 1)]
            if current_walls[2] == False and next_walls[0] == False:
                return True

    if direction == "north":
        if player_y > 0:
            next_walls = pac_walls[(player_x, player_y - 1)]
            if current_walls[0] == False and next_walls[2] == False:
                return True

    return False


def draw_player(screen, direction_pac, way, player_x, player_y):
    screen.blit(direction_pac[way], (player_x, player_y))


def update_player_pos(player_x, player_y, way, dt):
    speed = settings.PLAYER_SPEED
    distance = speed * dt

    if way == "east":
        player_x += distance
    elif way == "west":
        player_x -= distance
    elif way == "north":
        player_y -= distance
    elif way == "south":
        player_y += distance

    return player_x, player_y


def move_pacman(
        player_x, player_y, maze_x, maze_y,
        way, next_way, all_walls, dt, reference_pos
    ):

    if way == "east":
        distance = player_x - reference_pos[0]
    elif way == "west":
        distance = reference_pos[0] - player_x
    elif way == "south":
        distance = player_y - reference_pos[1]
    elif way == "north":
        distance = reference_pos[1] - player_y
    else:
        distance = 0

    if distance >= settings.CELL_SIZE:

        if way == "east":
            maze_x += 1
            player_x = reference_pos[0] + settings.CELL_SIZE
            reference_pos = (player_x, reference_pos[1])

        elif way == "west":
            maze_x -= 1
            player_x = reference_pos[0] - settings.CELL_SIZE
            reference_pos = (player_x, reference_pos[1])

        elif way == "south":
            maze_y += 1
            player_y = reference_pos[1] + settings.CELL_SIZE
            reference_pos = (reference_pos[0], player_y)

        elif way == "north":
            maze_y -= 1
            player_y = reference_pos[1] - settings.CELL_SIZE
            reference_pos = (reference_pos[0], player_y)

        if can_we_move(all_walls, maze_x, maze_y, next_way):
            way = next_way

    if can_we_move(all_walls, maze_x, maze_y, way):
        player_x, player_y = update_player_pos(
            player_x, player_y, way, dt
        )
    elif can_we_move(all_walls, maze_x, maze_y, next_way):
        way = next_way
        player_x, player_y = update_player_pos(
            player_x, player_y, way, dt
        )
    return (
        player_x, player_y, maze_x, maze_y,
        way, reference_pos
    )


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
    pacgum_obj = Pacgum(maze)
    pacgum_pos, super_pacgum_pos = pacgum_obj.pacgum_positions()

    player_pos = (
        settings.MAZE_COLS // 2 - 1,
        settings.MAZE_ROWS // 2 - 1
    )

    player_image = pygame.transform.scale(
        import_image.img_pac_open,
        (settings.PLAYER_SIZE, settings.PLAYER_SIZE)
    )

    maze_x = settings.MAZE_COLS // 2 - 1
    maze_y = settings.MAZE_ROWS // 2 - 1

    player_x = (
        settings.MARGIN_X
        + maze_x * settings.CELL_SIZE
        + settings.CELL_SIZE // 2 - 18
    )
    player_y = (
        settings.MARGIN_Y
        + maze_y * settings.CELL_SIZE
        + settings.CELL_SIZE // 2 - 18
    )

    all_walls = maze_obj.pac_walls

    pac_ferme = pygame.transform.scale(
        import_image.img_pac_close,
        (settings.PLAYER_SIZE, settings.PLAYER_SIZE)
    )

    pac_right = pygame.transform.rotate(player_image, 0)
    pac_left = pygame.transform.rotate(player_image, 180)
    pac_top = pygame.transform.rotate(player_image, 90)
    pac_bottom = pygame.transform.rotate(player_image, 270)

    direction_pac = {
        "east": pac_right,
        "west": pac_left,
        "north": pac_top,
        "south": pac_bottom
    }

    way = "east"
    next_way = "east"

    dt = clock.tick(settings.FPS) / 1000

    reference_pos = (player_x, player_y)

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
                    next_way = "east"
                elif event.key == pygame.K_a:
                    next_way = "west"
                elif event.key == pygame.K_w:
                    next_way = "north"
                elif event.key == pygame.K_s:
                    next_way = "south"

        screen.fill(BACKGROUND)

        player_x, player_y, maze_x, maze_y, way, reference_pos = move_pacman(
            player_x, player_y, maze_x, maze_y,
            way, next_way, all_walls, dt, reference_pos
        )

        player_pos = (maze_x, maze_y)

        pacgum_pos, super_pacgum_pos, score = pacgum_obj.eat_pacgum(
            player_pos,
            pacgum_pos,
            super_pacgum_pos,
            score
        )

        maze_obj.draw_maze(screen)

        screen.blit(
            direction_pac[way],
            (player_x, player_y)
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