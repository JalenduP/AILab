import heapq

# Graph representation
graph = {
    'a': {'b': 5, 'c': 2, 'd': 3},
    'b': {'a': 5, 'c': 2, 'f': 3},
    'c': {'a': 2, 'b': 2, 'd': 1, 'e': 2, 'f': 6},
    'd': {'a': 3, 'c': 1, 'e': 4},
    'e': {'c': 2, 'd': 4, 'f': 4},
    'f': {'b': 3, 'c': 6, 'e': 4}
}

# Heuristic values h(n) given in the problem
heuristics = {
    'a': 6,
    'b': 2,
    'c': 5,
    'd': 6,
    'e': 4,
    'f': 0
}

def a_star(graph, heuristics, start, goal):
    # Priority queue stores tuples of (f_score, g_score, current_node, path)
    pq = [(heuristics[start], 0, start, [start])]
    visited = {}

    while pq:
        f_score, g_score, node, path = heapq.heappop(pq)

        if node in visited and visited[node] <= g_score:
            continue
        visited[node] = g_score

        if node == goal:
            return g_score, path

        for neighbor, weight in graph[node].items():
            new_g = g_score + weight
            new_f = new_g + heuristics[neighbor]
            if neighbor not in visited or new_g < visited[neighbor]:
                heapq.heappush(pq, (new_f, new_g, neighbor, path + [neighbor]))

    return float('inf'), []

# Execute A* Search
start_node, goal_node = 'a', 'f'
cost, path = a_star(graph, heuristics, start_node, goal_node)

print("--- A* Search Algorithm Result ---")
print(f"Shortest Path: {' -> '.join(path)}")
print(f"Total Path Cost: {cost}")