import os

from dotenv import load_dotenv
from google import get_distance_matrix
from tester import Tester



if __name__ == "__main__":

    load_dotenv()
    API_KEY = os.getenv("GOOGLE_API_KEY")

    address_list, distance_matrix = get_distance_matrix(API_KEY, 'data_10')

    tester1 = Tester(address_list, distance_matrix)
    tester1.run_test(run_time = 10, verbose = True)
    #tester1.run_test(run_time=20)
    #tester1.run_test(run_time=30)
    tester1.print_results()