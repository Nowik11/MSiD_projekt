import pprint
import random
import time
import numpy as np

def evaluate(solution_vector, distance_matrix):

    idx_from = solution_vector
    idx_to = np.roll(solution_vector, -1)
    return np.sum(distance_matrix[idx_from, idx_to])

def optimize(   problem_size, problem,
                n_ants = 32,
                run_time = 50,
                alpha = 2,
                beta = 1,
                evaporation = 0.3,
                q= None ):

    # problem initialization
    problem = np.array(problem, dtype = float)

    if q is None:
        q = np.max(problem)

    np.fill_diagonal(problem, np.inf)
    problem[problem == 0] = 1e-10
    pheromones = np.ones((problem_size, problem_size))

    #creating distance matrix ( constant for the whole algorithm )
    heuristic = (1 / problem) ** beta

    global_best_distance = float("inf")
    global_best_path = None
    start_time = time.time()

    #main loop
    while (time.time() - start_time) < run_time:

        all_paths = np.zeros((n_ants, problem_size), dtype=int)
        all_distances = np.zeros(n_ants)

        #creating probability matrix
        prob_matrix = (pheromones ** alpha) * heuristic


        #constructing solutions by each ant
        for ant in range(n_ants):

            #choose starting location randomly, initialize path table
            visited = np.zeros(problem_size, dtype=int)
            current = np.random.choice(range(problem_size))
            visited[0] = current

            #initialize mask for already visited locations
            mask = np.ones(problem_size, dtype=bool)
            mask[current] = False

            #loop for choosing next locations
            for i in range(1, problem_size):

                #calculate probabilities for each next location
                probabilities = prob_matrix[current] * mask
                prob_sum = np.sum(probabilities)

                #security check if probabilities are not all zero
                if prob_sum > 0:
                    #choice based on probability table
                    probabilities = probabilities / prob_sum
                    next_city = np.random.choice(range(problem_size), p=probabilities)
                else:
                    #random choice
                    unvisited = np.where(mask)[0]
                    next_city = np.random.choice(unvisited)

                #saving chosen location and updating already visited mask
                visited[i]=next_city
                mask[next_city] = False
                current = next_city

            #evaluate distance of path chosen by this ant, add to all paths
            distance = evaluate(visited, problem)
            all_paths[ant]= visited
            all_distances[ant] = distance

            #check if this path is the best one so far
            if distance < global_best_distance:
                global_best_distance = distance
                global_best_path = visited.copy()

        # evaporate pheromones on the graph
        pheromones *= (1 - evaporation)

        # add new pheromones for paths chosen by ants in this iteration
        for ant in range(n_ants):
            path = all_paths[ant]
            distance = all_distances[ant]
            idx_from = path
            idx_to = np.roll(path, -1)
            pheromones[idx_from, idx_to] += q/distance

    #return best solution found
    return global_best_path, global_best_distance