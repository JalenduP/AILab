import random

# Objective & Fitness Function: f(x) = 15x - x^2
def decode_binary(binary_str):
    """Converts a 4-bit binary string to an integer x."""
    return int(binary_str, 2)

def calculate_fitness(binary_str):
    """Evaluates fitness score f(x)."""
    x = decode_binary(binary_str)
    return 15 * x - (x ** 2)

def run_genetic_algorithm(pop_size=4, generations=10, crossover_rate=0.8, mutation_rate=0.05):
    # Step 1: Generate initial random population of 4-bit strings (0000 to 1111)
    population = [f"{random.randint(0, 15):04b}" for _ in range(pop_size)]
    
    print("=== Question 1: Genetic Algorithm for Maximizing f(x) = 15x - x^2 ===")
    
    for gen in range(generations):
        # Evaluate fitness for each gene in current population
        fitnesses = [calculate_fitness(ind) for ind in population]
        best_fitness = max(fitnesses)
        best_gene = population[fitnesses.index(best_fitness)]
        best_x = decode_binary(best_gene)
        
        print(f"Generation {gen:2d} | Best Gene: {best_gene} | Best x: {best_x:2d} | Max Fitness: {best_fitness:2d}")
        
        # Optimal check (Max of 15x - x^2 is 56 at x = 7 or x = 8)
        if best_fitness == 56:
            print(f"\n[+] Optimal solution reached at Generation {gen}!")
            break

        # Step 2: Selection using Roulette Wheel
        total_fitness = sum(fitnesses)
        if total_fitness == 0:
            selection_probabilities = [1 / pop_size] * pop_size
        else:
            selection_probabilities = [f / total_fitness for f in fitnesses]
        
        mating_pool = random.choices(population, weights=selection_probabilities, k=pop_size)
        
        # Step 3: Crossover and Mutation to form next generation
        next_generation = []
        for i in range(0, pop_size, 2):
            parent1, parent2 = mating_pool[i], mating_pool[i+1]
            child1, child2 = parent1, parent2
            
            # Single-point Crossover
            if random.random() < crossover_rate:
                crossover_point = random.randint(1, 3)
                child1 = parent1[:crossover_point] + parent2[crossover_point:]
                child2 = parent2[:crossover_point] + parent1[crossover_point:]
            
            # Bit-flip Mutation
            child1 = "".join([bit if random.random() > mutation_rate else str(1 - int(bit)) for bit in child1])
            child2 = "".join([bit if random.random() > mutation_rate else str(1 - int(bit)) for bit in child2])
            
            next_generation.extend([child1, child2])
            
        population = next_generation

if __name__ == "__main__":
    run_genetic_algorithm()