import random
import time
import numpy as np

class Result:
    def __init__(self, path, distance):
        self.path = path
        self.distance = distance


def evaluate(solution_vector, distance_matrix):

    idx_from = solution_vector
    idx_to = np.roll(solution_vector, -1)
    return np.sum(distance_matrix[idx_from, idx_to])

def optimize(   problem_size, problem,
                n_ants = 10,
                run_time = 50,
                alpha = 1,
                beta = 2,
                evaporation = 0.5,
                q= 100):

    problem = np.array(problem, dtype = float)
    np.fill_diagonal(problem, np.inf)
    problem[problem == 0] = 1e-10
    pheromones = np.ones((problem_size, problem_size))
    heuristic = (1 / problem) ** beta

    global_best_distance = float("inf")
    global_best_path = None
    start_time = time.time()
    while (time.time() - start_time) < run_time:

        all_paths = np.zeros((n_ants, problem_size), dtype=int)
        all_distances = np.zeros(n_ants)

        prob_matrix = (pheromones ** alpha) * heuristic

        for ant in range(n_ants):

            visited = np.zeros(problem_size, dtype=int)
            current = np.random.choice(range(problem_size))
            visited[0] = current

            mask = np.ones(problem_size, dtype=bool)
            mask[current] = False


            for i in range(1, problem_size):

                probabilities = prob_matrix[current] * mask
                prob_sum = np.sum(probabilities)

                if prob_sum > 0:
                    probabilities = probabilities / prob_sum
                    next_city = np.random.choice(range(problem_size), p=probabilities)
                else:
                    unvisited = np.where(mask)[0]
                    next_city = np.random.choice(unvisited)

                visited[i]=next_city
                mask[next_city] = False
                current = next_city

            distance = evaluate(visited, problem)
            all_paths[ant]= visited
            all_distances[ant] = distance

            if distance < global_best_distance:
                global_best_distance = distance
                global_best_path = visited.copy()

        pheromones *= (1 - evaporation)

        for ant in range(n_ants):
            path = all_paths[ant]
            distance = all_distances[ant]
            idx_from = path
            idx_to = np.roll(path, -1)
            pheromones[idx_from, idx_to] += q/distance

    return Result(global_best_path, global_best_distance)