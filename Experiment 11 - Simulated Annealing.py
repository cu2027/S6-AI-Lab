import math
import random

cities = ['A', 'B', 'C', 'D']

distance = {
    ('A', 'A'): 0,  ('A', 'B'): 10, ('A', 'C'): 15, ('A', 'D'): 20,
    ('B', 'A'): 10, ('B', 'B'): 0,  ('B', 'C'): 35, ('B', 'D'): 25,
    ('C', 'A'): 15, ('C', 'B'): 35, ('C', 'C'): 0,  ('C', 'D'): 30,
    ('D', 'A'): 20, ('D', 'B'): 25, ('D', 'C'): 30, ('D', 'D'): 0
}


def calculate_cost(tour):
    cost = 0
    for i in range(len(tour) - 1):
        cost += distance[(tour[i], tour[i + 1])]
    cost += distance[(tour[-1], tour[0])]  # return to start
    return cost

def generate_neighbor(tour):
    new_tour = tour[:]
    i, j = random.sample(range(1, len(tour)), 2)  # avoid swapping start city
    new_tour[i], new_tour[j] = new_tour[j], new_tour[i]
    return new_tour

def simulated_annealing():
    # Step 1: Initial Tour
    current_tour = ['A', 'B', 'C', 'D']
    current_cost = calculate_cost(current_tour)

    best_tour = current_tour[:]
    best_cost = current_cost

    # Step 2: Parameters
    T = 100           # Initial temperature
    alpha = 0.9       # Cooling factor
    Tmin = 1          # Stop temperature

    print("Initial Tour:", current_tour, "Cost:", current_cost)

    # Step 3: Annealing Loop
    while T > Tmin:
        # Generate neighbor
        neighbor = generate_neighbor(current_tour)
        neighbor_cost = calculate_cost(neighbor)

        # Step 4: Acceptance Decision
        delta = neighbor_cost - current_cost

        if delta <= 0:
            current_tour = neighbor
            current_cost = neighbor_cost
        else:
            probability = math.exp(-delta / T)
            if random.random() < probability:
                current_tour = neighbor
                current_cost = neighbor_cost

        # Update best solution
        if current_cost < best_cost:
            best_tour = current_tour[:]
            best_cost = current_cost

        # Step 5: Cooling
        T *= alpha

    return best_tour, best_cost

best_tour, best_cost = simulated_annealing()
print("\nBest Tour Found:", " → ".join(best_tour + [best_tour[0]]))
print("Minimum Distance:", best_cost)