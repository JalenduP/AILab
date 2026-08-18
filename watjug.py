from collections import deque

def solve_water_jug(cap_a=4, cap_b=3, target=2):
    # State representation: (jug_a_water, jug_b_water)
    queue = deque([(0, 0)])
    visited = {(0, 0)}
    parent = {}

    while queue:
        a, b = queue.popleft()

        if a == target:
            # Reconstruct sequence of states
            path = []
            curr = (a, b)
            while curr in parent:
                path.append(curr)
                curr = parent[curr]
            path.append((0, 0))
            return path[::-1]

        # Generate all 6 possible valid state transitions
        transitions = [
            (cap_a, b),           # Fill Jug A
            (a, cap_b),           # Fill Jug B
            (0, b),               # Empty Jug A
            (a, 0),               # Empty Jug B
            # Pour A -> B
            (a - min(a, cap_b - b), b + min(a, cap_b - b)),
            # Pour B -> A
            (a + min(b, cap_a - a), b - min(b, cap_a - a))
        ]

        for next_state in transitions:
            if next_state not in visited:
                visited.add(next_state)
                parent[next_state] = (a, b)
                queue.append(next_state)

    return None

path = solve_water_jug()
print("Step-by-step state transitions (4L Jug, 3L Jug):")
for step, state in enumerate(path):
    print(f"Step {step}: 4L Jug = {state[0]}L, 3L Jug = {state[1]}L")