import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap


def find_points(grid):
    start = None
    goal = None

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == 'S':
                start = (i, j)
            elif grid[i][j] == 'G':
                goal = (i, j)

    return start, goal


def inside(grid, r, c):
    rows = len(grid)
    cols = len(grid[0])

    return 0 <= r < rows and 0 <= c < cols


def wall(grid, r, c):
    return grid[r][c] == '#'


def valid(grid, r, c):
    if not inside(grid, r, c):
        return False

    if wall(grid, r, c):
        return False

    return True


def draw_step(grid, path_part, title):
    rows = len(grid)
    cols = len(grid[0])

    pic = np.zeros((rows, cols))

    start, goal = find_points(grid)

    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == '#':
                pic[i][j] = 1
            elif grid[i][j] == 'S':
                pic[i][j] = 2
            elif grid[i][j] == 'G':
                pic[i][j] = 3
            else:
                pic[i][j] = 0

    if path_part is not None:
        for cell in path_part:
            if cell != start and cell != goal:
                pic[cell[0]][cell[1]] = 4

    colors = ['white', 'black', 'green', 'red', 'yellow']
    cmap = ListedColormap(colors)

    plt.clf()
    plt.imshow(pic, cmap=cmap)

    plt.xticks(np.arange(-0.5, cols, 1), [])
    plt.yticks(np.arange(-0.5, rows, 1), [])
    plt.grid(color='gray', linewidth=1)

    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == 'S':
                plt.text(
                    j, i, 'S',
                    ha='center',
                    va='center',
                    color='black',
                    fontsize=14,
                    fontweight='bold'
                )

            elif grid[i][j] == 'G':
                plt.text(
                    j, i, 'G',
                    ha='center',
                    va='center',
                    color='white',
                    fontsize=14,
                    fontweight='bold'
                )

            elif path_part is not None and (i, j) in path_part and grid[i][j] not in ['S', 'G']:
                plt.text(
                    j, i, '*',
                    ha='center',
                    va='center',
                    color='black',
                    fontsize=16,
                    fontweight='bold'
                )

    plt.title(title)


def show_grid(grid, title="Maze"):
    plt.figure(figsize=(7, 7))
    draw_step(grid, None, title)
    plt.show()


def animate_path(grid, path, title="Maze Animation", delay=0.25):
    if path is None:
        print("No path to animate.")
        return

    plt.figure(figsize=(7, 7))

    for step in range(len(path)):
        path_part = path[:step + 1]
        current_title = f"{title} | Step {step}/{len(path) - 1}"

        draw_step(grid, path_part, current_title)
        plt.pause(delay)

    plt.show()


def print_path(grid, path):
    copy = [row[:] for row in grid]

    if path is not None:
        for r, c in path:
            if copy[r][c] not in ['S', 'G']:
                copy[r][c] = '*'

    for row in copy:
        print(' '.join(row))