from __future__ import annotations

import random
import time


Tour = list[int]  # ordered list of city indices
Distance = list[list[float]]  # symmetric distance matrix


def tour_length(tour: Tour, dist: Distance) -> float:
    total = sum(dist[tour[i]][tour[i + 1]] for i in range(len(tour) - 1))
    total += dist[tour[-1]][tour[0]]  # return to start
    return total


def tour_fitness(tour: Tour, dist: Distance) -> float:
    return 1.0 / tour_length(tour, dist)


def random_tour(n: int) -> Tour:

    tour = list(range(n))
    random.shuffle(tour)
    return tour

def initialize_population(bee_count: int, location_count: int ) -> list[Tour]:

    population: list[Tour] = []

    for _ in range(bee_count):
        population.append(random_tour(location_count))

    return population




def two_opt_swap(tour: Tour, i: int, k: int) -> Tour:
    return tour[:i + 1] + tour[i + 1:k + 1][::-1] + tour[k + 1:]


def two_opt_improve(tour: Tour, dist: Distance,
                    max_tries: int = 50) -> Tour:

    n = len(tour)
    best = tour[:]
    best_len = tour_length(best, dist)

    for _ in range(max_tries):
        i, k = sorted(random.sample(range(n), 2))
        candidate = two_opt_swap(best, i, k)
        cand_len = tour_length(candidate, dist)
        if cand_len < best_len:
            best = candidate
            best_len = cand_len

    return best

def improve(tour: Tour, dist: Distance, index : int):

    best_tour, best_distance = tour, tour_length(tour, dist)

    return_flag = False

    temp_tour = tour[0:index] + tour[index+1:]
    for i in range(len(temp_tour)):
        new_tour = temp_tour[0:i] + [tour[index]] + temp_tour[i:]
        new_distance = tour_length(new_tour, dist)
        if new_distance < best_distance:
            best_tour, best_distance = new_tour, new_distance
            return_flag = True

    return best_tour, return_flag

# ===========================================================================
# Phase 1 – Employed bee phase
# ===========================================================================

def employed_bee_phase(population: list[Tour],
                       trial_counts: list[int],
                       dist: Distance) -> tuple[list[Tour], list[int]]:

    for i, tour in enumerate(population):
        candidate = two_opt_improve(tour, dist)
        if tour_length(candidate, dist) < tour_length(tour, dist):
            population[i] = candidate
            trial_counts[i] = 0
        else:
            trial_counts[i] += 1
    return population, trial_counts

def employed_bee_phase2(population: list[Tour],
                       trial_counts: list[int],
                       dist: Distance) -> tuple[list[Tour], list[int]]:

    for i, tour in enumerate(population):
        candidate, flag = improve(tour, dist, random.randint(0, len(tour)-1))
        if flag:
            population[i] = candidate
            trial_counts[i] = 0
        else:
            trial_counts[i] += 1
    return population, trial_counts


# ===========================================================================
# Phase 2 – Onlooker bee phase
# ===========================================================================

def compute_selection_probs(population: list[Tour],
                            dist: Distance) -> list[float]:

    fitnesses = [tour_fitness(t, dist) for t in population]
    total = sum(fitnesses)
    return [f / total for f in fitnesses]


def roulette_select(probs: list[float]) -> int:

    r = random.random()
    cumulative = 0.0
    for idx, p in enumerate(probs):
        cumulative += p
        if r <= cumulative:
            return idx
    return len(probs) - 1  # fallback


def onlooker_bee_phase(population: list[Tour],
                       trial_counts: list[int],
                       dist: Distance) -> tuple[list[Tour], list[int]]:

    bee_count = len(population)
    probs = compute_selection_probs(population, dist)

    for _ in range(bee_count):
        idx = roulette_select(probs)
        candidate = two_opt_improve(population[idx], dist)
        if tour_length(candidate, dist) < tour_length(population[idx], dist):
            population[idx] = candidate
            trial_counts[idx] = 0
        else:
            trial_counts[idx] += 1

    return population, trial_counts


# ===========================================================================
# Phase 3 – Scout bee phase
# ===========================================================================

def scout_bee_phase(population: list[Tour],
                    trial_counts: list[int],
                    limit: int,
                    location_count: int) -> tuple[list[Tour], list[int]]:

    for i in range(len(population)):
        if trial_counts[i] > limit:
            population[i] = random_tour(location_count)
            trial_counts[i] = 0
    return population, trial_counts


def update_best(population: list[Tour],
                dist: Distance,
                best_tour: Tour,
                best_length: float) -> tuple[Tour, float]:

    for tour in population:
        length = tour_length(tour, dist)
        if length < best_length:
            best_tour = tour[:]
            best_length = length
    return best_tour, best_length




def bee_colony_optimization( location_count : int, dist : Distance,
        bee_count: int = 30,
        limit: int = None,
        run_time: int = 50):


    if location_count < 4:
        raise ValueError("Need at least 4 locations.")

    if limit is None:
        limit = bee_count * location_count // 2

    # --- Initialisation ---------------------------------------------------
    population = initialize_population(bee_count, location_count)
    trial_counts = [0] * bee_count

    best_tour, best_length = update_best(population, dist, None, float("inf"))

    start_time = time.time()

    # --- Main loop --------------------------------------------------------
    while (time.time() - start_time) < run_time:

        # Phase 1 – employed bees exploit their sources
        population, trial_counts = employed_bee_phase2(
            population, trial_counts, dist)

        # Phase 2 – onlooker bees choose & improve promising sources
        population, trial_counts = onlooker_bee_phase(
            population, trial_counts, dist)

        # Phase 3 – scout bees replace exhausted sources
        population, trial_counts = scout_bee_phase(
            population, trial_counts, limit, location_count)

        # Track global best
        best_tour, best_length = update_best(
            population, dist, best_tour, best_length)

    return best_tour, best_length