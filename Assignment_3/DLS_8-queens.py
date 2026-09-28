def get_blank_pos(state):
    for r in range(3):
        for c in range(3):
            if state[r][c] == 0:
                return r, c

def get_neighbors(state):
    r, c = get_blank_pos(state)
    moves = [('Up', -1, 0), ('Down', 1, 0), ('Left', 0, -1), ('Right', 0, 1)]
    neighbors = []
    
    for move_name, dr, dc in moves:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            new_state = [list(row) for row in state]
            new_state[r][c], new_state[nr][nc] = new_state[nr][nc], new_state[r][c]
            neighbors.append((move_name, tuple(tuple(row) for row in new_state)))
            
    return neighbors

def dls_8_puzzle(start_state, goal_state, max_depth):
    start_tuple = tuple(tuple(row) for row in start_state)
    goal_tuple = tuple(tuple(row) for row in goal_state)
    
    nodes_generated = 1
    visited = set()

    def recursive_dls(current_state, path, depth):
        nonlocal nodes_generated
        if current_state == goal_tuple:
            return path
        if depth == max_depth:
            return None
        
        visited.add((current_state, depth))
        
        for move, neighbor in get_neighbors(current_state):
            nodes_generated += 1
            if (neighbor, depth + 1) not in visited:
                result = recursive_dls(neighbor, path + [move], depth + 1)
                if result is not None:
                    return result
        return None

    solution_path = recursive_dls(start_tuple, [], 0)
    return solution_path, nodes_generated

starting_state = [
    [1, 2, 3],
    [4, 0, 6],
    [7, 5, 8]
]
goal_state = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]
depth_limit = 10

moves_seq, nodes_count = dls_8_puzzle(starting_state, goal_state, depth_limit)

print("Whether goal is found within depth limit:", "Yes" if moves_seq is not None else "No")
print("Sequence of moves:", moves_seq)
print("Total nodes generated:", nodes_count)