from collections import deque

# Input grid size
rows = int(input("Enter number of rows (>=10): "))
cols = int(input("Enter number of columns (>=10): "))

print("Enter the parking grid row by row (space separated):")

grid = []

for i in range(rows):
    grid.append(input().split())

# Find Entrance
entrance = None

for i in range(rows):
    for j in range(cols):
        if grid[i][j] == 'E':
            entrance = (i, j)

if entrance is None:
    print("Entrance not found.")
    exit()

# BFS
queue = deque([entrance])
visited = set([entrance])
parent = {}

directions = [(-1,0),(1,0),(0,-1),(0,1)]

target = None

while queue:
    x, y = queue.popleft()

    if grid[x][y] == 'A':
        target = (x, y)
        break

    for dx, dy in directions:
        nx = x + dx
        ny = y + dy

        if (0 <= nx < rows and
            0 <= ny < cols and
            (nx, ny) not in visited):

            if grid[nx][ny] in ['R', 'A']:
                visited.add((nx, ny))
                parent[(nx, ny)] = (x, y)
                queue.append((nx, ny))

# Output
if target is None:
    print("No reachable parking space found.")

else:
    path = []

    node = target

    while node != entrance:
        path.append(node)
        node = parent[node]

    path.append(entrance)

    path.reverse()

    print("\nNearest available parking space:", target)
    print("Number of movements required:", len(path)-1)

    print("Route:")

    print(" -> ".join(map(str, path)))