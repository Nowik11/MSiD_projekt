import os

from dotenv import load_dotenv
from google import get_distance_matrix
from tester import Tester



if __name__ == "__main__":

    load_dotenv()
    API_KEY = os.getenv("GOOGLE_API_KEY")

    with open("address_list.txt") as f:
        address_list = f.read().splitlines()

    distance_matrix = get_distance_matrix(API_KEY, address_list)

    tester1 = Tester(address_list, distance_matrix)

    tester1.run_test(run_time = 10)

    tester1.print_results()