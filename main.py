from astar import run_astar
from qlearning import run_qlearning


# S = Start
# G = Goal
# # = Wall
# . = Empty cell

# maze = [
#     ['S', '.', '.', '.', 'G'],
#     ['.', '#', '#', '#', '.'],
#     ['.', '.', '.', '.', '.']
# ]
# # In Q-Learning it finds long path, but it is valid.



maze = [
    ['S', '.', '.', '.', '#', '.', '.', '.', '.', '.'],
    ['#', '#', '#', '.', '#', '.', '#', '#', '#', '.'],
    ['.', '.', '.', '.', '.', '.', '#', '.', '.', '.'],
    ['.', '#', '#', '#', '#', '.', '#', '.', '#', '#'],
    ['.', '.', '.', '.', '#', '.', '.', '.', '.', '.'],
    ['#', '#', '#', '.', '#', '#', '#', '#', '#', '.'],
    ['.', '.', '.', '.', '.', '.', '.', '.', '#', '.'],
    ['.', '#', '#', '#', '#', '#', '#', '.', '#', '.'],
    ['.', '.', '.', '.', '.', '.', '#', '.', '.', '.'],
    ['#', '#', '#', '#', '#', '.', '.', '.', '#', 'G']
]

def main():
    _, astar_len, visited, astar_time = run_astar(maze)

    _, q_len, _, _ = run_qlearning(maze)

    print()
    print("=" * 50)
    print("FINAL COMPARISON")
    print("=" * 50)
    print("A* path length:", astar_len)
    print("Q-learning path length:", q_len)
    print("A* visited nodes:", visited)
    print("A* execution time:", round(astar_time, 6), "seconds")

    if astar_len is not None and q_len is not None:
        if astar_len == q_len:
            print("Result: Q-learning learned an optimal path equal to A*.")
        elif q_len > astar_len:
            print("Result: Q-learning learned a valid path, but it is longer than A*.")
        else:
            print("Result: Q-learning path is shorter, check if the maze/action logic is correct.")
    else:
        print("Result: One of the methods did not find a valid path.")


if __name__ == "__main__":
    main()