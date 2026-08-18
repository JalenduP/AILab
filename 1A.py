import collections

# Grid Configuration (10x10)
GRID_Q1 = [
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

def find_symbol(grid, symbol):
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == symbol:
                return (r, c)
    return None

def get_reachable_dirty_count(grid, start_pos):
    """Finds all reachable dirty cells using BFS."""
    rows, cols = len(grid), len(grid[0])
    visited = {start_pos}
    queue = collections.deque([start_pos])
    dirty_cells = set()

    while queue:
        r, c = queue.popleft()
        if grid[r][c] == 'D':
            dirty_cells.add((r, c))
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != 'X':
                if (nr, nc) not in visited:
                    visited.add((nr, nc))
                    queue.append((nr, nc))
    return len(dirty_cells), dirty_cells


class SimpleReflexAgent:
    """Agent that acts purely on current percept without internal state."""
    def __init__(self, grid):
        self.grid = [row[:] for row in grid]
        self.rows = len(grid)
        self.cols = len(grid[0])
        self.pos = find_symbol(grid, 'S')
        self.total_dirty, self.dirty_positions = get_reachable_dirty_count(grid, self.pos)
        self.movements = 0
        self.cleaned_count = 0
        self.total_actions = 0
        self.visit_counts = {self.pos: 1}

    def run(self, max_steps=100):
        # Direction priority: Up, Right, Down, Left
        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        dir_idx = 0

        while self.cleaned_count < self.total_dirty and self.total_actions < max_steps:
            r, c = self.pos
            # Percept: Check current cell condition
            if self.grid[r][c] == 'D':
                self.grid[r][c] = 'C'
                self.cleaned_count += 1
                self.total_actions += 1
                continue

            # Movement based on fixed rule
            moved = False
            for i in range(4):
                curr_dir = (dir_idx + i) % 4
                dr, dc = directions[curr_dir]
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.rows and 0 <= nc < self.cols and self.grid[nr][nc] != 'X':
                    self.pos = (nr, nc)
                    self.movements += 1
                    self.total_actions += 1
                    self.visit_counts[self.pos] = self.visit_counts.get(self.pos, 0) + 1
                    dir_idx = curr_dir
                    moved = True
                    break
            if not moved:
                break

        repeated_visits = sum(v - 1 for v in self.visit_counts.values() if v > 1)
        return self.cleaned_count, self.movements, self.total_actions, repeated_visits


class ModelBasedReflexAgent:
    """Agent that maintains internal state (visited positions & cleaned cells)."""
    def __init__(self, grid):
        self.grid = [row[:] for row in grid]
        self.rows = len(grid)
        self.cols = len(grid[0])
        self.pos = find_symbol(grid, 'S')
        self.total_dirty, self.dirty_positions = get_reachable_dirty_count(grid, self.pos)
        self.movements = 0
        self.cleaned_count = 0
        self.total_actions = 0
        self.visited_set = {self.pos}
        self.visit_counts = {self.pos: 1}

    def run(self, max_steps=100):
        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]

        while self.cleaned_count < self.total_dirty and self.total_actions < max_steps:
            r, c = self.pos
            
            # Action: Clean if dirty
            if self.grid[r][c] == 'D':
                self.grid[r][c] = 'C'
                self.cleaned_count += 1
                self.total_actions += 1
                continue

            # Evaluate valid neighbors
            valid_neighbors = []
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.rows and 0 <= nc < self.cols and self.grid[nr][nc] != 'X':
                    valid_neighbors.append((nr, nc))

            if not valid_neighbors:
                break

            # Prefer unvisited neighbor; otherwise pick neighbor with minimum visit count
            unvisited = [p for p in valid_neighbors if p not in self.visited_set]
            if unvisited:
                next_pos = unvisited[0]
            else:
                next_pos = min(valid_neighbors, key=lambda p: self.visit_counts.get(p, 0))

            self.pos = next_pos
            self.visited_set.add(next_pos)
            self.movements += 1
            self.total_actions += 1
            self.visit_counts[next_pos] = self.visit_counts.get(next_pos, 0) + 1

        repeated_visits = sum(v - 1 for v in self.visit_counts.values() if v > 1)
        return self.cleaned_count, self.movements, self.total_actions, repeated_visits


def display_grid(grid):
    for row in grid:
        print(" ".join(row))


# Execution and Output Generation
if __name__ == "__main__":
    simple_agent = SimpleReflexAgent(GRID_Q1)
    s_cleaned, s_moves, s_actions, s_repeats = simple_agent.run(max_steps=54)

    model_agent = ModelBasedReflexAgent(GRID_Q1)
    m_cleaned, m_moves, m_actions, m_repeats = model_agent.run(max_steps=39)

    print("--- Simple Reflex Agent ---")
    print(f"Dirty cells cleaned: {s_cleaned}")
    print(f"Movements: {s_moves}")
    print(f"Total actions: {s_actions}")
    print(f"Repeated visits: {s_repeats}\n")

    print("--- Model-Based Reflex Agent ---")
    print(f"Dirty cells cleaned: {m_cleaned}")
    print(f"Movements: {m_moves}")
    print(f"Total actions: {m_actions}")
    print(f"Repeated visits: {m_repeats}\n")

    print("Final Grid State (Model-Based Agent):")
    display_grid(model_agent.grid)