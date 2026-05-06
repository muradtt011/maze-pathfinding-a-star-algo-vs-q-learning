import random
import numpy as np
import matplotlib.pyplot as plt

random.seed(126)
np.random.seed(126)

from maze import find_points, inside, wall, animate_path, show_grid, print_path


moves = [
    (-1, 0),  # up
    (1, 0),   # down
    (0, -1),  # left
    (0, 1)    # right
]


def move_agent(grid, state, action):
    r, c = state
    dr, dc = moves[action]

    nr = r + dr
    nc = c + dc

    if not inside(grid, nr, nc):
        return state, -10, False

    if wall(grid, nr, nc):
        return state, -10, False

    if grid[nr][nc] == 'G':
        return (nr, nc), 100, True

    return (nr, nc), -1, False


def make_q(grid):
    rows = len(grid)
    cols = len(grid[0])

    q = {}

    for i in range(rows):
        for j in range(cols):
            if grid[i][j] != '#':
                q[(i, j)] = [0.0, 0.0, 0.0, 0.0]

    return q


def pick_action(q, state, eps):
    x = random.random()

    if x < eps:
        return random.randint(0, 3)

    values = q[state]
    best = max(values)

    choices = []

    for i in range(len(values)):
        if values[i] == best:
            choices.append(i)

    return random.choice(choices)


def train(
    grid,
    episodes=1000,
    max_steps=200,
    alpha=0.1,
    gamma=0.95,
    eps=1.0,
    eps_decay=0.995,
    min_eps=0.05
):
    start, goal = find_points(grid)

    if start is None or goal is None:
        print("Start or goal is missing!")
        return None, [], []

    q = make_q(grid)

    rewards = []
    steps_list = []
    success = []

    for ep in range(episodes):
        state = start
        total = 0
        steps = 0
        reached = False

        for step in range(max_steps):
            action = pick_action(q, state, eps)

            next_state, reward, done = move_agent(grid, state, action)

            old = q[state][action]
            next_best = max(q[next_state])

            new = old + alpha * (reward + gamma * next_best - old)

            q[state][action] = new

            state = next_state
            total += reward
            steps += 1

            if done:
                reached = True
                break

        eps = max(min_eps, eps * eps_decay)

        rewards.append(total)
        steps_list.append(steps)
        success.append(1 if reached else 0)

        if (ep + 1) % 200 == 0:
            last_success = sum(success[-200:])
            print(
                "Episode:",
                ep + 1,
                "| Total reward:",
                total,
                "| Steps:",
                steps,
                "| Epsilon:",
                round(eps, 3),
                "| Success last 200:",
                f"{last_success}/200"
            )

    return q, rewards, steps_list


def find_path(grid, q, max_steps=200):
    start, goal = find_points(grid)

    if start is None or goal is None:
        return None

    state = start
    path = [state]
    seen = set()

    for step in range(max_steps):
        if state == goal:
            return path

        seen.add(state)

        values = q[state]
        action = int(np.argmax(values))

        next_state, reward, done = move_agent(grid, state, action)

        if next_state == state:
            return None

        if next_state in seen:
            return None

        path.append(next_state)
        state = next_state

        if done:
            return path

    return None


def show_graphs(rewards, steps_list):
    plt.figure(figsize=(10, 5))
    plt.plot(rewards)
    plt.xlabel("Episode")
    plt.ylabel("Total Reward")
    plt.title("Q-learning Training: Episode vs Total Reward")
    plt.grid(True)
    plt.show()

    plt.figure(figsize=(10, 5))
    plt.plot(steps_list)
    plt.xlabel("Episode")
    plt.ylabel("Steps")
    plt.title("Q-learning Training: Episode vs Steps")
    plt.grid(True)
    plt.show()


def run_qlearning(grid):
    # q, rewards, steps_list = train (
    #     grid,
    #     episodes=5,
    #     max_steps=50,
    #     alpha=0.5,
    #     gamma=0.9,
    #     eps=1.0,
    #     eps_decay=0.8,
    #     min_eps=0.05
    # )
    #Q-Learning is very slow to learn in this case.

    q, rewards, steps_list = train(
        grid,
        episodes=600,
        max_steps=200,
        alpha=0.1,
        gamma=0.95,
        eps=1.0,
        eps_decay=0.995,
        min_eps=0.05
    )

    if q is None:
        show_grid(grid, "Q-learning Maze | Unreachable")
        return None, None, rewards, steps_list

    path = find_path(grid, q)

    print()
    print("=" * 50)
    print("Q-LEARNING FINAL RESULT")
    print("=" * 50)

    if path is None:
        print("The agent did not learn a valid path.")
        length = None
        show_grid(grid, "Q-learning Maze | Unreachable")
    else:
        length = len(path) - 1

        print("The agent learned a valid path!")
        print("Learned path length:", length)
        print("Learned path:", path)
        print()
        print_path(grid, path)

        title = f"Q-learning Path Animation | Path length: {length}"
        animate_path(grid, path, title, delay=0.35)

    show_graphs(rewards, steps_list)

    return path, length, rewards, steps_list