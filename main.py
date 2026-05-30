import os

from dotenv import load_dotenv
from google import get_distance_matrix
from tester import Tester
from beeColonyOptimization import bee_colony_optimization


if __name__ == "__main__":

    load_dotenv()
    API_KEY = os.getenv("GOOGLE_API_KEY")

    address_list, distance_matrix = get_distance_matrix(API_KEY, 'data_50')

    #bee_colony_optimization(len(address_list), distance_matrix, run_time=5)

    tester1 = Tester(address_list, distance_matrix)
    tester1.run_test(run_time = 30, verbose = True)
    #tester1.run_test(run_time=20)
    #tester1.run_test(run_time=30)
    tester1.print_results()