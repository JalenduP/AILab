def solve_q2_mrv_forward_checking():
    variables = ['AI', 'DBMS', 'OS', 'CN']
    
    # Binary inequality constraints
    constraints = [
        ('AI', 'DBMS'), ('AI', 'OS'),
        ('DBMS', 'CN'), ('OS', 'CN')
    ]
    
    # Pre-build adjacency mapping
    adj = {v: set() for v in variables}
    for u, v in constraints:
        adj[u].add(v)
        adj[v].add(u)

    initial_domains = {
        'AI': [1, 2, 3],
        'DBMS': [1, 2, 4],
        'OS': [2, 3, 4],
        'CN': [1, 3, 4]
    }

    def print_domains(domains):
        for v in variables:
            print(f"  {v:<5} | {domains[v]}")

    def backtrack(assignment, current_domains, step=1):
        if len(assignment) == len(variables):
            return assignment

        # Select variable with Minimum Remaining Values (MRV)
        unassigned = [v for v in variables if v not in assignment]
        var = min(unassigned, key=lambda v: len(current_domains[v]))

        print(f"--- Step {step} ---")
        print(f"1. Variable selected using MRV: {var}")

        for val in list(current_domains[var]):
            print(f"2. Value assigned: {val}")
            
            # Deep copy of current domains for forward checking
            new_domains = {v: list(current_domains[v]) for v in variables}
            new_domains[var] = [val]
            
            # Apply Forward Checking to neighbors
            failure = False
            for neighbor in adj[var]:
                if neighbor not in assignment:
                    if val in new_domains[neighbor]:
                        new_domains[neighbor].remove(val)
                    if not new_domains[neighbor]:
                        failure = True

            print("3. Updated domains after Forward Checking:")
            print_domains(new_domains)

            if not failure:
                print("4. Whether backtracking is required: No\n")
                assignment[var] = val
                result = backtrack(assignment, new_domains, step + 1)
                if result:
                    return result
                del assignment[var]

            print("4. Whether backtracking is required: Yes (Domain Wipeout)\n")

        return None

    print("=== Question 2: MRV + Forward Checking ===")
    print("Initial Domains:")
    print_domains(initial_domains)
    print()

    solution = backtrack({}, initial_domains)
    print("Final Valid Timetable:")
    for course, slot in solution.items():
        print(f"  {course}: Slot {slot}")


if __name__ == "__main__":
    solve_q2_mrv_forward_checking()