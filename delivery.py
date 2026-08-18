from collections import deque
import heapq

# --- PART A: GOAL-BASED AGENT (BFS) ---
def bfs_route(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    q = deque([start])
    visited = {start}
    parent = {}
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    while q:
        r, c = q.popleft()
        if (r, c) == goal:
            path = []
            curr = goal
            while curr in parent:
                path.append(curr)
                curr = parent[curr]
            path.append(start)
            return path[::-1]
            
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != 'X':
                if (nr, nc) not in visited:
                    visited.add((nr, nc))
                    parent[(nr, nc)] = (r, c)
                    q.append((nr, nc))
    return []

def run_goal_agent(grid, start, package, goal):
    route1 = bfs_route(grid, start, package)
    route2 = bfs_route(grid, package, goal)
    total_moves = (len(route1) - 1) + (len(route2) - 1)
    return route1, route2, total_moves

# --- PART B: UTILITY-BASED AGENT (Dijkstra / UCS) ---
def utility_route(grid, cost_matrix, start, goal):
    rows, cols = len(grid), len(grid[0])
    pq = [(0, start[0], start[1])] # (accumulated_cost, row, col)
    min_costs = {start: 0}
    parent = {}
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    while pq:
        cost, r, c = heapq.heappop(pq)
        
        if (r, c) == goal:
            path = []
            curr = goal
            while curr in parent:
                path.append(curr)
                curr = parent[curr]
            path.append(start)
            return path[::-1], cost
            
        if cost > min_costs.get((r, c), float('inf')):
            continue
            
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != 'X':
                # Cell cost lookup from cost matrix
                step_cost = cost_matrix[nr][nc]
                new_cost = cost + step_cost
                
                if new_cost < min_costs.get((nr, nc), float('inf')):
                    min_costs[(nr, nc)] = new_cost
                    parent[(nr, nc)] = (r, c)
                    heapq.heappush(pq, (new_cost, nr, nc))
    return [], 0

# Sample 10x10 Setup
delivery_grid = [
    ['S', 'R', 'R', 'X', 'R', 'R', 'R', 'R', 'R', 'R'],
    ['X', 'X', 'R', 'R', 'R', 'X', 'R', 'X', 'R', 'R'],
    ['R', 'R', 'R', 'X', 'R', 'R', 'R', 'P', 'R', 'R'],
    ['R', 'X', 'R', 'R', 'R', 'X', 'R', 'R', 'R', 'X'],
    ['R', 'R', 'R', 'X', 'R', 'R', 'X', 'R', 'R', 'R'],
    ['X', 'R', 'R', 'R', 'R', 'R', 'R', 'R', 'X', 'R'],
    ['R', 'R', 'X', 'R', 'X', 'R', 'R', 'R', 'R', 'R'],
    ['R', 'R', 'R', 'R', 'R', 'X', 'R', 'X', 'R', 'R'],
    ['R', 'X', 'R', 'R', 'R', 'R', 'R', 'R', 'R', 'R'],
    ['R', 'R', 'R', 'X', 'R', 'R', 'R', 'R', 'X', 'G']
]

# Generate mock variable cost matrix for utility evaluation
# Cost = 0.4*Dist + 0.3*Energy + 0.2*Risk + 0.1*Traffic
cost_grid = [[1.5 for _ in range(10)] for _ in range(10)] 

S, P, G = (0, 0), (2, 7), (9, 9)

# Execution
g_r1, g_r2, g_moves = run_goal_agent(delivery_grid, S, P, G)
u_r1, c1 = utility_route(delivery_grid, cost_grid, S, P)
u_r2, c2 = utility_route(delivery_grid, cost_grid, P, G)

print("--- Goal-Based Agent ---")
print(f"Movements to Package: {len(g_r1)-1}, Movements to Goal: {len(g_r2)-1}, Total: {g_moves}")

print("\n--- Utility-Based Agent ---")
print(f"Total Movements: {(len(u_r1)-1) + (len(u_r2)-1)}, Total Weighted Cost: {c1 + c2:.2f}")