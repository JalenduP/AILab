from collections import deque

INITIAL_STATE = (
    (1, 2, 3),
    ('#', 4, 6),
    (7, 5, 8)
)

GOAL_STATE = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, '#')
)

def find_blank(state):
    for r in range(3):
        for c in range(3):
            if state[r][c] == '#':
                return r, c

def get_neighbors(state):
    r, c = find_blank(state)
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Up, Down, Left, Right
    neighbors = []

    for dr, dc in moves:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            # Create a mutable copy of the state
            state_list = [list(row) for row in state]
            # Swap blank with target cell
            state_list[r][c], state_list[nr][nc] = state_list[nr][nc], state_list[r][c]
            neighbors.append(tuple(tuple(row) for row in state_list))

    return neighbors

def print_board(state):
    for row in state:
        print(" ".join(str(cell) for cell in row))
    print()

def solve_bfs(start, goal):
    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        curr_state, path = queue.popleft()

        if curr_state == goal:
            return path

        for neighbor in get_neighbors(curr_state):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return None

# Execute BFS
path = solve_bfs(INITIAL_STATE, GOAL_STATE)

print("--- 8-Puzzle Solution using BFS ---")
print(f"Total Moves: {len(path) - 1}\n")
for step, state in enumerate(path):
    print(f"Step {step}:")
    print_board(state)