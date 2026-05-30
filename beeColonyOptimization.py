from __future__ import annotations

import time
import numpy as np



def evaluate(solution, distance_matrix) -> float:

    idx_from = solution
    idx_to = np.roll(solution, -1)
    return np.sum(distance_matrix[idx_from, idx_to])



def initialize_population(bee_count: int, location_count: int ):

    population = np.array([np.random.permutation(location_count) for _ in range(bee_count)])
    return population



def two_opt_improve(solution, dist, max_length, attempts = 10):
    best = solution.copy()
    best_length = evaluate(best, dist)

    did_improve = False

    while attempts > 0:
        i = np.random.randint(0,len(best) - max_length)
        j = i + np.random.randint(0,max_length) + 1

        candidate = solution.copy()
        candidate[i:j + 1] = solution[i:j + 1][::-1]

        candidate_length = evaluate(candidate, dist)
        if candidate_length < best_length:
            did_improve = True
            best = candidate
            best_length = candidate_length
        attempts -= 1

    return did_improve, best

# Phase 1 – Worker bee phase

def worker_bee_phase(bee_count, population, neighbourhood_size, dist, attempts):

    population_lengths = np.array( [ evaluate(population[i],dist ) for i in range(len(population)) ] )
    fitness = 1 / population_lengths
    probabilities = fitness / fitness.sum()

    updates = np.zeros( len(neighbourhood_size) )

    for _ in range(bee_count):
        idx = np.random.choice(np.arange(len(population)), p=probabilities)
        success, population[idx] = two_opt_improve(population[idx], dist, neighbourhood_size[idx], attempts)
        if success:
            updates[idx] += 1
    neighbourhood_size[updates == 0] -= 1



# Phase 2 – Scout bee phase

def scout_bee_phase(population, neighbourhood_size, location_count: int, neighbourhood_start_size):

    depleted_solutions = neighbourhood_size <= 0

    if np.sum(depleted_solutions) == 0:
        return
    population[depleted_solutions] = [np.random.permutation(location_count) for _ in range(np.sum(depleted_solutions))]
    neighbourhood_size[depleted_solutions] = neighbourhood_start_size



def best_in_population(population, dist):

    return min( [ (solution, evaluate(solution, dist)) for solution in population], key=lambda x: x[1] )



def bee_colony_optimization( location_count : int, dist : list[list[int]],
        bee_count: int = 100,
        scout_count: int = 20,
        run_time: int = 50,
        two_opt_attempts: int = 10):



    distance_matrix = np.array(dist, dtype=int)

    neighbourhood_start_size = location_count // 5

    # --- Initialisation ---------------------------------------------------
    population = initialize_population(scout_count, location_count)

    neighbourhood_size = np.array([neighbourhood_start_size] * len(population) )

    best_tour, best_length = best_in_population(population, distance_matrix)

    start_time = time.time()

    # --- Main loop --------------------------------------------------------
    while (time.time() - start_time) < run_time:

        # Phase 1 – worker bees search neighbourhoods for improvements
        worker_bee_phase(bee_count, population, neighbourhood_size, distance_matrix, two_opt_attempts)

        # Phase 2 – scout bees replace too small neighbourhoods
        scout_bee_phase( population, neighbourhood_size, location_count, neighbourhood_start_size)

        # Track global best
        candidate = best_in_population(population, distance_matrix)
        if candidate[1] < best_length:
            best_tour, best_length = candidate

    return best_tour, best_length

if __name__ == "__main__":
    pass