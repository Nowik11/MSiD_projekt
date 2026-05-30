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



def two_opt_improve(solution, dist, max_length):
    best = solution.copy()
    best_length = evaluate(best, dist)

    did_improve = False

    attempts = 5
    while attempts > 0:
        i, j = np.random.choice(len(best), size=2, replace=False)
        if i > j:
            i, j = j, i
        if j - i > max_length:
            continue

        candidate = best.copy()
        candidate[i:j + 1] = best[i:j + 1][::-1]

        candidate_length = evaluate(candidate, dist)
        if candidate_length < best_length:
            did_improve = True
            best = candidate
            best_length = candidate_length
        attempts -= 1

    return did_improve, best

# Phase 1 – Worker bee phase

def worker_bee_phase(bee_count, population, neighbourhood_size, dist):

    population_lengths = np.array( [ evaluate(population[i],dist ) for i in range(len(population)) ] )
    ranks = np.argsort(np.argsort( population_lengths) )
    ranks += 1
    probabilities = ranks / ranks.sum()

    updates = np.zeros( len(neighbourhood_size) )

    for _ in range(bee_count):
        idx = np.random.choice(np.arange(len(population)), p=probabilities)
        success, population[idx] = two_opt_improve(population[idx], dist, neighbourhood_size[idx])
        if success:
            updates[idx] += 1
    neighbourhood_size[updates == 0] -= 2




# Phase 2 – Scout bee phase

def scout_bee_phase(population,
                    neighbourhood_size,
                    location_count: int):

    depleted_solutions = neighbourhood_size <= 0

    if np.sum(depleted_solutions) == 0:
        return
    population[depleted_solutions] = [np.random.permutation(location_count) for _ in range(np.sum(depleted_solutions))]
    neighbourhood_size[depleted_solutions] = location_count - 2



def best_in_population(population, dist):

    return max( [ (solution, evaluate(solution, dist)) for solution in population], key=lambda x: x[1] )



def bee_colony_optimization( location_count : int, dist : list[list[int]],
        bee_count: int = 200,
        scout_count: int = 10,
        run_time: int = 50):


    if location_count < 4:
        raise ValueError("Need at least 4 locations.")


    distance_matrix = np.array(dist, dtype=int)

    # --- Initialisation ---------------------------------------------------
    population = initialize_population(scout_count, location_count)

    neighbourhood_size = np.array([location_count-2] * len(population) )

    best_tour, best_length = best_in_population(population, distance_matrix)

    start_time = time.time()

    # --- Main loop --------------------------------------------------------
    while (time.time() - start_time) < run_time:

        # Phase 1 – worker bees search neighbourhoods for improvements
        worker_bee_phase(bee_count, population, neighbourhood_size, distance_matrix)

        # Phase 2 – scout bees replace too small neighbourhoods
        scout_bee_phase( population, neighbourhood_size, location_count)

        # Track global best
        candidate = best_in_population(population, distance_matrix)
        if candidate[1] < best_length:
            best_tour, best_length = candidate

    return best_tour, best_length