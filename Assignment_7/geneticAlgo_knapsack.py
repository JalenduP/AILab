import random

# Problem Parameters
ITEMS = [
    {"name": "A", "weight": 7, "value": 500},
    {"name": "B", "weight": 2, "value": 400},
    {"name": "C", "weight": 1, "value": 700},
    {"name": "D", "weight": 9, "value": 200},
]
MAX_KNAPSACK_WEIGHT = 15

def calculate_fitness(binary_str):
    """Calculates total value if total weight <= 15kg, otherwise assigns penalty 0."""
    total_weight = 0
    total_value = 0
    
    for bit, item in zip(binary_str, ITEMS):
        if bit == '1':
            total_weight += item['weight']
            total_value += item['value']
            
    # Penalty rule: zero fitness if total weight exceeds capacity
    if total_weight > MAX_KNAPSACK_WEIGHT:
        return 0
    
    return total_value

def run_knapsack_ga(pop_size=6, generations=15, crossover_rate=0.8, mutation_rate=0.1):
    # Step 1: Generate initial random population of 4-bit strings
    population = [f"{random.randint(0, 15):04b}" for _ in range(pop_size)]
    
    print("=== Question 2: Genetic Algorithm for 0/1 Knapsack Problem ===")
    
    for gen in range(generations):
        # Evaluate fitness for each gene
        fitnesses = [calculate_fitness(ind) for ind in population]
        best_fitness = max(fitnesses)
        best_gene = population[fitnesses.index(best_fitness)]
        
        # Details for output logging
        picked_items = [ITEMS[i]['name'] for i, bit in enumerate(best_gene) if bit == '1']
        total_weight = sum(ITEMS[i]['weight'] for i, bit in enumerate(best_gene) if bit == '1')
        
        print(f"Gen {gen:2d} | Gene: {best_gene} | Items: {picked_items} | Weight: {total_weight:2d}kg | Total Value: Rs. {best_fitness}")
        
        # Step 2: Selection using Roulette Wheel
        total_fitness = sum(fitnesses)
        if total_fitness == 0:
            selection_probabilities = [1 / pop_size] * pop_size
        else:
            selection_probabilities = [f / total_fitness for f in fitnesses]
            
        mating_pool = random.choices(population, weights=selection_probabilities, k=pop_size)
        
        # Step 3: Single-point Crossover & Bit-flip Mutation
        next_generation = []
        for i in range(0, pop_size, 2):
            parent1, parent2 = mating_pool[i], mating_pool[i+1]
            child1, child2 = parent1, parent2
            
            # Crossover
            if random.random() < crossover_rate:
                crossover_point = random.randint(1, 3)
                child1 = parent1[:crossover_point] + parent2[crossover_point:]
                child2 = parent2[:crossover_point] + parent1[crossover_point:]
                
            # Mutation
            child1 = "".join([bit if random.random() > mutation_rate else str(1 - int(bit)) for bit in child1])
            child2 = "".join([bit if random.random() > mutation_rate else str(1 - int(bit)) for bit in child2])
            
            next_generation.extend([child1, child2])
            
        population = next_generation

if __name__ == "__main__":
    run_knapsack_ga()