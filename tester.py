from antColonyOptimization import optimize
from beeColonyOptimization import bee_colony_optimization
from google import generate_google_maps_links

class Result:
    def __init__(self, path, distance, run_time):
        self.path = path
        self.distance = distance
        self.run_time = run_time

class Tester:
    def __init__(self, addresses: list[str], distance_matrix: list[list[float]]) -> None:
        self.addresses = addresses
        self.distance_matrix = distance_matrix
        self.ant_results = []
        self.bee_results = []

    def run_test(self, run_time, verbose=False):
        path, distance = optimize( len(self.addresses), self.distance_matrix, run_time=run_time )
        self.ant_results.append( Result(path, distance, run_time) )

        if verbose:
            self.print_solution(path, distance)

        path, distance = bee_colony_optimization( len(self.addresses), self.distance_matrix, run_time=run_time )
        self.bee_results.append( Result(path, distance, run_time) )

        if verbose:
            self.print_solution(path, distance)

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