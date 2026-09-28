import heapq

# Graph representation using adjacency list with edge weights
graph = {
    'a': {'b': 5, 'c': 2, 'd': 3},
    'b': {'a': 5, 'c': 2, 'f': 3},
    'c': {'a': 2, 'b': 2, 'd': 1, 'e': 2, 'f': 6},
    'd': {'a': 3, 'c': 1, 'e': 4},
    'e': {'c': 2, 'd': 4, 'f': 4},
    'f': {'b': 3, 'c': 6, 'e': 4}
}

def dijkstra(graph, start, goal):
    # Priority queue stores tuples of (cost, current_node, path)
    pq = [(0, start, [start])]
    visited = {}

    while pq:
        cost, node, path = heapq.heappop(pq)

        if node in visited and visited[node] <= cost:
            continue
        visited[node] = cost

        if node == goal:
            return cost, path

        for neighbor, weight in graph[node].items():
            new_cost = cost + weight
            if neighbor not in visited or new_cost < visited[neighbor]:
                heapq.heappush(pq, (new_cost, neighbor, path + [neighbor]))

    return float('inf'), []

# Execute Dijkstra
start_node, goal_node = 'a', 'f'
cost, path = dijkstra(graph, start_node, goal_node)

print("--- Dijkstra's Algorithm Result ---")
print(f"Shortest Path: {' -> '.join(path)}")
print(f"Total Path Cost: {cost}")