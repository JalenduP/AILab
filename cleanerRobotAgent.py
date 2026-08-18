def simple_reflex_agent(grid_input):
    grid = [row[:] for row in grid_input] # Copy grid
    rows, cols = len(grid), len(grid[0])
    
    # Locate Start 'S'
    pos = [(r, c) for r in range(rows) for c in range(cols) if grid[r][c] == 'S'][0]
    total_dirty = sum(row.count('D') for row in grid)
    
    cleaned = 0
    movements = 0
    actions = 0
    repeated_visits = 0
    visited_history = set([pos])
    
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)] # Priority: Up, Down, Left, Right
    
    while cleaned < total_dirty and movements < 200: # Cap to prevent infinite loops
        r, c = pos
        actions += 1
        
        # Rule 1: If current cell is dirty, clean it
        if grid[r][c] == 'D':
            grid[r][c] = 'C'
            cleaned += 1
            continue
            
        # Rule 2: Move based on fixed direction priority without memory
        moved = False
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != 'X':
                if (nr, nc) in visited_history:
                    repeated_visits += 1
                visited_history.add((nr, nc))
                pos = (nr, nc)
                movements += 1
                moved = True
                break
        if not moved:
            break
            
    return cleaned, movements, actions, repeated_visits

def model_based_agent(grid_input):
    grid = [row[:] for row in grid_input]
    rows, cols = len(grid), len(grid[0])
    
    pos = [(r, c) for r in range(rows) for c in range(cols) if grid[r][c] == 'S'][0]
    total_dirty = sum(row.count('D') for row in grid)
    
    cleaned = 0
    movements = 0
    actions = 0
    repeated_visits = 0
    
    visited_cells = {pos}
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    while cleaned < total_dirty and movements < 200:
        r, c = pos
        actions += 1
        
        if grid[r][c] == 'D':
            grid[r][c] = 'C'
            cleaned += 1
            continue
            
        # Select unvisited neighbors first
        unvisited = []
        valid_neighbors = []
        
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != 'X':
                valid_neighbors.append((nr, nc))
                if (nr, nc) not in visited_cells:
                    unvisited.append((nr, nc))
                    
        if unvisited:
            next_pos = unvisited[0]
        elif valid_neighbors:
            next_pos = valid_neighbors[0]
            repeated_visits += 1
        else:
            break
            
        visited_cells.add(next_pos)
        pos = next_pos
        movements += 1

    return cleaned, movements, actions, repeated_visits

# Sample 10x10 Grid Test
grid_cleaner = [
    ['S', 'C', 'D', 'C', 'X', 'C', 'C', 'D', 'C', 'C'],
    ['C', 'X', 'C', 'C', 'C', 'C', 'X', 'C', 'D', 'C'],
    ['D', 'C', 'C', 'X', 'D', 'C', 'C', 'C', 'C', 'C'],
    ['C', 'C', 'X', 'C', 'C', 'C', 'D', 'X', 'C', 'C'],
    ['C', 'D', 'C', 'C', 'X', 'C', 'C', 'C', 'C', 'D'],
    ['C', 'C', 'C', 'D', 'C', 'C', 'X', 'C', 'C', 'C'],
    ['X', 'C', 'C', 'C', 'C', 'D', 'C', 'C', 'X', 'C'],
    ['C', 'C', 'D', 'X', 'C', 'C', 'C', 'D', 'C', 'C'],
    ['C', 'X', 'C', 'C', 'D', 'C', 'C', 'C', 'C', 'C'],
    ['D', 'C', 'C', 'C', 'C', 'X', 'C', 'C', 'D', 'C']
]

c1, m1, a1, r1 = simple_reflex_agent(grid_cleaner)
c2, m2, a2, r2 = model_based_agent(grid_cleaner)

print(f"--- Simple Reflex Agent ---\nDirty Cleaned: {c1}, Movements: {m1}, Actions: {a1}, Repeated Visits: {r1}\n")
print(f"--- Model-Based Reflex Agent ---\nDirty Cleaned: {c2}, Movements: {m2}, Actions: {a2}, Repeated Visits: {r2}")