from __future__ import annotations

import random
import time
from pprint import pprint

import numpy as np


def evaluate(solution, distance_matrix) -> float:

    idx_from = solution
    idx_to = np.roll(solution, -1)
    return np.sum(distance_matrix[idx_from, idx_to])


def initialize_population(bee_count: int, location_count: int ):

    population = np.array([np.random.permutation(location_count) for _ in range(bee_count)])
    return population


def two_opt_improve(solution, dist, attempts=30):
    best = solution.copy()
    best_length = evaluate(best, dist)

    did_improve = False

    for _ in range(attempts):
        i, j = np.random.choice(len(best), size=2, replace=False)
        if i > j:
            i, j = j, i

        candidate = best.copy()
        candidate[i:j + 1] = best[i:j + 1][::-1]  # reverse the segment

        candidate_length = evaluate(candidate, dist)
        if candidate_length < best_length:
            did_improve = True
            best = candidate
            best_length = candidate_length

    return did_improve, best

def insertion_improve(solution, dist):
    best = solution.copy()
    best_length = evaluate(best, dist)

    pick = np.random.randint(len(solution))
    value = best[pick]

    did_improve = False

    # Pre-build the array with the picked element removed
    remaining = np.delete(best, pick)

    for insert_at in range(len(solution)):
        if insert_at == pick:
            continue

        candidate = np.empty_like(best)
        candidate[:insert_at] = remaining[:insert_at]
        candidate[insert_at] = value
        candidate[insert_at+1:] = remaining[insert_at:]

        candidate_length = evaluate(candidate, dist)
        if candidate_length < best_length:
            did_improve = True
            best = candidate
            best_length = candidate_length

    return best, did_improve

# Phase 1 – Employed bee phase

def employed_bee_phase(population, trial_counts, dist):

    for i, solution in enumerate(population):
        population[i], flag = insertion_improve(solution, dist)
        if flag:
            trial_counts[i] = 0
        else:
            trial_counts[i] += 1



# Phase 2 – Onlooker bee phase

def onlooker_bee_phase(population, trial_counts, dist):

    bee_count = len(population)

    population_lengths = np.array( [ evaluate(population[i],dist ) for i in range(bee_count) ])
    ranks = np.argsort(np.argsort( population_lengths) )
    ranks += 1
    probabilities = ranks / ranks.sum()

    for _ in range(bee_count):
        idx = np.random.choice(np.arange(bee_count), p=probabilities)
        flag, population[idx] = two_opt_improve(population[idx], dist)
        if flag:
            trial_counts[idx] = 0
        else:
            trial_counts[idx] += 1



# Phase 3 – Scout bee phase

def scout_bee_phase(population,
                    trial_counts,
                    limit: int,
                    location_count: int):

    if np.sum(trial_counts > limit) == 0:
        return
    population[trial_counts > limit] = [np.random.permutation(location_count) for _ in range(np.sum(trial_counts > limit))]



def best_in_population(population,
                dist):

    return max( [ (solution, evaluate(solution, dist)) for solution in population], key=lambda x: x[1] )



def bee_colony_optimization( location_count : int, dist : list[list[int]],
        bee_count: int = 30,
        limit: int = None,
        run_time: int = 50):


    if location_count < 4:
        raise ValueError("Need at least 4 locations.")

    if limit is None:
        limit = bee_count * location_count // 2

    distance_matrix = np.array(dist, dtype=int)

    # --- Initialisation ---------------------------------------------------
    population = initialize_population(bee_count, location_count)
    trial_counts = np.zeros(bee_count, dtype=int)

    best_tour, best_length = best_in_population(population, distance_matrix)

    start_time = time.time()

    # --- Main loop --------------------------------------------------------
    while (time.time() - start_time) < run_time:

        # Phase 1 – employed bees exploit their sources
        employed_bee_phase( population, trial_counts, distance_matrix)

        # Phase 2 – onlooker bees choose & improve promising sources
        onlooker_bee_phase( population, trial_counts, distance_matrix)

        # Phase 3 – scout bees replace exhausted sources
        scout_bee_phase( population, trial_counts, limit, location_count)

        # Track global best
        candidate = best_in_population(population, distance_matrix)
        if candidate[1] < best_length:
            best_tour, best_length = candidate

    return best_tour, best_length