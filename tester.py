import os
from collections import defaultdict

from antColonyOptimization import optimize
from beeColonyOptimization import bee_colony_optimization
from google import generate_google_maps_links, get_distance_matrix

class Result:
    def __init__(self, path, distance, run_time):
        self.path = path
        self.distance = distance
        self.run_time = run_time


def dataset_size_test(run_time, API_KEY, number_of_reps = 10):

    ant_results :dict[int, list[Result]]= defaultdict(list)
    bee_results :dict[int, list[Result]]= defaultdict(list)
    for file in os.listdir('data'):

        if file.endswith(".txt"):
            address_list, matrix = get_distance_matrix(API_KEY, file.split(".txt")[0])
            print("Started test for dataset: " + file.split(".txt")[0])
            for _ in range(number_of_reps):
                path, distance = optimize( len(address_list), matrix, run_time=run_time, n_ants=64, evaporation=0.1 )
                ant_results[len(address_list)].append( Result(path, distance, run_time) )

                path, distance = bee_colony_optimization( len(address_list), matrix ,run_time=run_time, bee_count = 200, scout_count=15, two_opt_attempts= 10 )
                bee_results[len(address_list)].append( Result(path, distance, run_time) )

    return ant_results, bee_results

class Tester:
    def __init__(self, filename :str |None = None, API_KEY = None,addresses: list[str] | None = None, distance_matrix: list[list[float]] | None = None) -> None:

        if addresses is not None and distance_matrix is not None:
            self.addresses = addresses
            self.distance_matrix = distance_matrix
        elif filename is not None and API_KEY is not None:
            addresses, distance_matrix = get_distance_matrix(api_key=API_KEY,data_name=filename)
            self.addresses = addresses
            self.distance_matrix = distance_matrix
        else:
            raise ValueError("Either provide addresses and distance_matrix or filename and API_KEY, cannot start testing without data!")

        self.ant_results = defaultdict(list)
        self.bee_results = defaultdict(list)

    def run_test(self, run_time, verbose=False):
        '''path, distance = optimize( len(self.addresses), self.distance_matrix, run_time=run_time )
        self.ant_results[len(self.addresses)].append( Result(path, distance, run_time) )

        if verbose:
            self.print_solution(path, distance)'''

        path, distance = bee_colony_optimization( len(self.addresses), self.distance_matrix, run_time=run_time )
        self.bee_results[len(self.addresses)].append( Result(path, distance, run_time) )

        if verbose:
            self.print_solution(path, distance)


    def test_number_of_ants(self, run_time, numbers_of_ants=None, number_of_reps=10):
        if numbers_of_ants is None:
            numbers_of_ants = [2, 4, 8, 16, 32, 64,128]

        for number in numbers_of_ants:
            print(f"Testing {number} ants")
            for i in range(number_of_reps):
                path, distance = optimize( len(self.addresses), self.distance_matrix, run_time=run_time, n_ants=number)
                self.ant_results[number].append( Result(path, distance, run_time) )

    def test_evaporation_rates(self, run_time, evaporation_rates=None, number_of_reps=10):
        if evaporation_rates is None:
            evaporation_rates = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
        for evaporation_rate in evaporation_rates:
            print(f"Testing {evaporation_rate} evaporation rate")
            for i in range(number_of_reps):
                path, distance = optimize( len(self.addresses), self.distance_matrix, run_time=run_time, evaporation=evaporation_rate)
                self.ant_results[evaporation_rate].append( Result(path, distance, run_time))

    def test_bee_count(self, run_time, bee_counts=None, number_of_reps=10):
        if bee_counts is None:
            #bee_counts = [30,60,90,120,150,180,210]
            bee_counts = [150, 200, 250, 300, 350, 400]

        for number in bee_counts:
            print(f"Testing {number} bees")
            for i in range(number_of_reps):
                path, distance = bee_colony_optimization( len(self.addresses), self.distance_matrix ,run_time=run_time, bee_count=number, scout_count=20, two_opt_attempts= 10 )
                self.bee_results[number].append( Result(path, distance, run_time))

    def test_scout_count(self, run_time, scout_counts=None, number_of_reps=5):
        if scout_counts is None:
            scout_counts = [5,10,15,20,25]

        for number in scout_counts:
            print(f"Testing {number} scouts")
            for i in range(number_of_reps):
                path, distance = bee_colony_optimization( len(self.addresses), self.distance_matrix ,run_time=run_time, bee_count = 200, scout_count=number, two_opt_attempts= 10 )
                self.bee_results[number].append( Result(path, distance, run_time))

    def test_opt_attempts(self, run_time, opt_attempts=None, number_of_reps=5):
        if opt_attempts is None:
            opt_attempts = [5,10,15,20,25,30]

        for number in opt_attempts:
            print(f"Testing {number} opt_attempts")
            for i in range(number_of_reps):
                path, distance = bee_colony_optimization( len(self.addresses), self.distance_matrix ,run_time=run_time, bee_count = 200, scout_count=15, two_opt_attempts= number )
                self.bee_results[number].append( Result(path, distance, run_time))



    def print_solution(self, path, distance):
        if distance is not None and path is not None:
            ordered_addresses = [self.addresses[i] for i in path]
            ordered_addresses.append(self.addresses[path[0]])

            print("Optimized route:")
            for idx, addr in enumerate(ordered_addresses, start=1):
                print(f"{idx}: {addr}")

            print(f"Total length: {distance}")

            print("\nGoogle maps links (up to 10 stops per link):")
            links = generate_google_maps_links(ordered_addresses)
            for idx, link in enumerate(links, start=1):
                print(f"route {idx}: {link}")


    def print_results(self):
        for idx in range(len(self.ant_results)):
            print( f"In {self.ant_results[idx].run_time} seconds: Ants found: {self.ant_results[idx].distance} | Bees found: {self.bee_results[idx].distance}" )