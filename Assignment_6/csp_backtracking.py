def solve_q1_plain():
    """Standard Backtracking Search without heuristics."""
    variables = ['A', 'B', 'C', 'D', 'E']
    domains = {v: ['Red', 'Green', 'Blue'] for v in variables}
    neighbors = {
        'A': ['B', 'C'],
        'B': ['A', 'C', 'D', 'E'],
        'C': ['A', 'B', 'E'],
        'D': ['B', 'E'],
        'E': ['B', 'C', 'D']
    }
    
    stats = {'assignments': 0, 'backtracks': 0}

    def is_valid(var, val, assignment):
        for neighbor in neighbors[var]:
            if neighbor in assignment and assignment[neighbor] == val:
                return False
        return True

    def backtrack(assignment):
        if len(assignment) == len(variables):
            return assignment
        
        # Fixed order selection
        unassigned = [v for v in variables if v not in assignment]
        var = unassigned[0]
        
        for val in domains[var]:
            stats['assignments'] += 1
            if is_valid(var, val, assignment):
                assignment[var] = val
                result = backtrack(assignment)
                if result:
                    return result
                del assignment[var]
                stats['backtracks'] += 1
        return None

    print("=== Question 1: Standard Backtracking ===")
    solution = backtrack({})
    print(f"Solution: {solution}")
    print(f"Total Assignments: {stats['assignments']}, Total Backtracks: {stats['backtracks']}\n")


def solve_q1_mrv():
    """Backtracking Search using MRV Heuristic."""
    variables = ['A', 'B', 'C', 'D', 'E']
    domains = {v: ['Red', 'Green', 'Blue'] for v in variables}
    neighbors = {
        'A': ['B', 'C'],
        'B': ['A', 'C', 'D', 'E'],
        'C': ['A', 'B', 'E'],
        'D': ['B', 'E'],
        'E': ['B', 'C', 'D']
    }
    
    stats = {'assignments': 0, 'backtracks': 0}

    def is_valid(var, val, assignment):
        for neighbor in neighbors[var]:
            if neighbor in assignment and assignment[neighbor] == val:
                return False
        return True

    def get_remaining_values(var, assignment):
        return [val for val in domains[var] if is_valid(var, val, assignment)]

    def backtrack(assignment):
        if len(assignment) == len(variables):
            return assignment
        
        # Select unassigned variable with Minimum Remaining Values
        unassigned = [v for v in variables if v not in assignment]
        var = min(unassigned, key=lambda v: len(get_remaining_values(v, assignment)))
        
        for val in get_remaining_values(var, assignment):
            stats['assignments'] += 1
            assignment[var] = val
            result = backtrack(assignment)
            if result:
                return result
            del assignment[var]
            stats['backtracks'] += 1
        return None

    print("=== Question 1: MRV Backtracking ===")
    solution = backtrack({})
    print(f"Solution: {solution}")
    print(f"Total Assignments: {stats['assignments']}, Total Backtracks: {stats['backtracks']}\n")


if __name__ == "__main__":
    solve_q1_plain()
    solve_q1_mrv()