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
            state_list = [list(row) for row in state]
            state_list[r][c], state_list[nr][nc] = state_list[nr][nc], state_list[r][c]
            neighbors.append(tuple(tuple(row) for row in state_list))

    return neighbors

def print_board(state):
    for row in state:
        print(" ".join(str(cell) for cell in row))
    print()

def solve_dfs(start, goal, max_depth=30):
    # Stack stores (current_state, path, current_depth)
    stack = [(start, [start], 0)]
    visited = {start: 0}

    while stack:
        curr_state, path, depth = stack.pop()

        if curr_state == goal:
            return path

        if depth < max_depth:
            for neighbor in get_neighbors(curr_state):
                if neighbor not in visited or depth + 1 < visited[neighbor]:
                    visited[neighbor] = depth + 1
                    stack.append((neighbor, path + [neighbor], depth + 1))

    return None

# Execute DFS
path = solve_dfs(INITIAL_STATE, GOAL_STATE)

print("--- 8-Puzzle Solution using DFS ---")
print(f"Total Moves: {len(path) - 1}\n")
for step, state in enumerate(path):
    print(f"Step {step}:")
    print_board(state)