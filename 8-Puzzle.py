
from collections import deque

start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


def get_neighbors(state):
    zero = state.index(0)
    row, col = divmod(zero, 3)

    moves = []

    directions = [(-1, 0), (1, 0),
                  (0, -1), (0, 1)]

    for dr, dc in directions:
        r, c = row + dr, col + dc

        if 0 <= r < 3 and 0 <= c < 3:
            new_pos = r * 3 + c

            new_state = list(state)
            new_state[zero], new_state[new_pos] = (
                new_state[new_pos], new_state[zero])

            moves.append(tuple(new_state))

    return moves


def bfs(start, goal):
    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path

        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return None


path = bfs(start, goal)

if path:
    print("Solution found:")
    for state in path:
        for i in range(0, 9, 3):
            print(state[i:i+3])
        print()
    print("Steps:", len(path) - 1)
else:
    print("No solution exists")
