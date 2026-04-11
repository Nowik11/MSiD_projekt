import random

class ProblemInstance:
    solution_vector =[]
    value = 2147483647

    def __init__(self, solution_vector=None, solution_size=None):

        if solution_vector is not None:
            self.solution_vector = solution_vector

        elif solution_size is not None:
            self.solution_vector = list(range(solution_size))
            random.shuffle(self.solution_vector)

        else:
            raise ValueError("You must provide solution_vector or solution_size")

    def evaluate(self, distance_matrix):

        distance = 0

        for i in range(len(self.solution_vector)-1):
            distance += distance_matrix[self.solution_vector[i]][self.solution_vector[i+1]]

        value = distance
        return value
