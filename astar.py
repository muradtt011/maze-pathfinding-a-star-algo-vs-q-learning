import heapq
import time

from maze import find_points, valid, animate_path, show_grid, print_path


def dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def get_near(grid, cur):
    r, c = cur

    moves = [
        (-1, 0),  # up
        (1, 0),   # down
        (0, -1),  # left
        (0, 1)    # right
    ]

    near = []

    for dr, dc in moves:
        nr = r + dr
        nc = c + dc

        if valid(grid, nr, nc):
            near.append((nr, nc))

    return near


def make_path(parent, cur):
    path = [cur]

    while cur in parent:
        cur = parent[cur]
        path.append(cur)

    path.reverse()
    return path


def astar(grid):
    start, goal = find_points(grid)

    if start is None or goal is None:
        return None, 0

    heap = []
    heapq.heappush(heap, (0, start))

    parent = {}

    g = {}
    f = {}

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            g[(i, j)] = float('inf')
            f[(i, j)] = float('inf')

    g[start] = 0
    f[start] = dist(start, goal)

    seen = set()
    visited = 0

    while heap:
        cur_f, cur = heapq.heappop(heap)

        if cur in seen:
            continue

        seen.add(cur)
        visited += 1

        if cur == goal:
            path = make_path(parent, cur)
            return path, visited

        for nxt in get_near(grid, cur):
            new_g = g[cur] + 1

            if new_g < g[nxt]:
                parent[nxt] = cur
                g[nxt] = new_g
                f[nxt] = new_g + dist(nxt, goal)

                heapq.heappush(heap, (f[nxt], nxt))

    return None, visited


def run_astar(grid):
    start_time = time.perf_counter()

    path, visited = astar(grid)

    end_time = time.perf_counter()
    total_time = end_time - start_time

    ok = path is not None

    if ok:
        length = len(path) - 1
    else:
        length = None

    print("=" * 50)
    print("A* SEARCH RESULT")
    print("=" * 50)
    print("Reachable:", ok)
    print("Path length:", length)
    print("Nodes visited:", visited)
    print("Execution time:", round(total_time, 6), "seconds")

    if ok:
        print("Path:", path)
        print()
        print_path(grid, path)

        title = f"A* Path Animation | Path length: {length} | Visited: {visited}"
        animate_path(grid, path, title, delay=0.35)
    else:
        print("No path found from start to goal.")
        show_grid(grid, "A* Maze Pathfinding | Unreachable")

    return path, length, visited, total_time