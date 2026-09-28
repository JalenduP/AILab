import heapq
import itertools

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

def heuristic_mismatched(state, goal):
    """Calculates h(n): number of mismatched tiles excluding the blank '#'."""
    mismatches = 0
    for r in range(3):
        for c in range(3):
            if state[r][c] != '#' and state[r][c] != goal[r][c]:
                mismatches += 1
    return mismatches

def print_board(state):
    for row in state:
        print(" ".join(str(cell) for cell in row))
    print()

def solve_a_star_puzzle(start, goal):
    counter = itertools.count()  # Tie-breaker for priority queue
    g = 0
    h = heuristic_mismatched(start, goal)
    f = g + h
    
    # Priority Queue stores: (f, g, count, state, path)
    pq = [(f, g, next(counter), start, [start])]
    visited = {}

    while pq:
        f_score, g_score, _, curr_state, path = heapq.heappop(pq)

        if curr_state in visited and visited[curr_state] <= g_score:
            continue
        visited[curr_state] = g_score

        if curr_state == goal:
            return path

        for neighbor in get_neighbors(curr_state):
            new_g = g_score + 1
            if neighbor not in visited or new_g < visited[neighbor]:
                new_h = heuristic_mismatched(neighbor, goal)
                new_f = new_g + new_h
                heapq.heappush(pq, (new_f, new_g, next(counter), neighbor, path + [neighbor]))

    return None

# Execute A* Search
path = solve_a_star_puzzle(INITIAL_STATE, GOAL_STATE)

print("--- 8-Puzzle Solution using A* Algorithm ---")
print(f"Total Moves: {len(path) - 1}\n")
for step, state in enumerate(path):
    h_val = heuristic_mismatched(state, GOAL_STATE)
    g_val = step
    print(f"Step {step} | g(n) = {g_val}, h(n) = {h_val}, f(n) = {g_val + h_val}:")
    print_board(state)