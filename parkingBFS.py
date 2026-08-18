from collections import deque

def find_nearest_parking(grid):
    rows, cols = len(grid), len(grid[0])
    start = None

    # Locate Entrance 'E'
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 'E':
                start = (r, c)
                break

    queue = deque([start])
    visited = {start}
    parent = {}
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)] # Up, Down, Left, Right

    while queue:
        r, c = queue.popleft()

        # Stop as soon as the first reachable Available ('A') parking spot is found
        if grid[r][c] == 'A':
            path = []
            curr = (r, c)
            while curr in parent:
                path.append(curr)
                curr = parent[curr]
            path.append(start)
            path.reverse()
            return (r, c), len(path) - 1, path

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            # Valid cell check: inside bounds, unvisited, and traversable ('R' or 'A')
            if 0 <= nr < rows and 0 <= nc < cols:
                if (nr, nc) not in visited and grid[nr][nc] in ['R', 'A']:
                    visited.add((nr, nc))
                    parent[(nr, nc)] = (r, c)
                    queue.append((nr, nc))

    return None, 0, []

# Sample 10x10 Grid Test
grid = [
    ['E', 'R', 'R', 'X', 'R', 'R', 'R', 'R', 'R', 'R'],
    ['X', 'X', 'R', 'R', 'R', 'X', 'R', 'X', 'R', 'R'],
    ['A', 'R', 'R', 'X', 'R', 'R', 'R', 'O', 'R', 'R'],
    ['R', 'X', 'R', 'R', 'R', 'X', 'R', 'R', 'R', 'X'],
    ['R', 'R', 'R', 'X', 'R', 'R', 'X', 'R', 'R', 'R'],
    ['X', 'R', 'R', 'R', 'R', 'R', 'R', 'R', 'X', 'R'],
    ['R', 'R', 'X', 'R', 'X', 'R', 'R', 'R', 'R', 'R'],
    ['R', 'R', 'R', 'R', 'R', 'X', 'R', 'X', 'R', 'R'],
    ['R', 'X', 'R', 'R', 'R', 'R', 'R', 'R', 'R', 'R'],
    ['R', 'R', 'R', 'X', 'R', 'R', 'R', 'R', 'X', 'A']
]

spot, moves, route = find_nearest_parking(grid)
print(f"Nearest available parking space: {spot}")
print(f"Number of movements required: {moves}")
print(f"Route: {' -> '.join(map(str, route))}")