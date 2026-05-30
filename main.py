import os
import pprint

from dotenv import load_dotenv
from tester import Tester, dataset_size_test
import plotter



if __name__ == "__main__":

    load_dotenv()
    API_KEY = os.getenv("GOOGLE_API_KEY")

    #--------------------------------------------------------------#
    #--Test dataset size with constant runtime on both algorithms--#
    #--------------------------------------------------------------#

    size_test_ants, size_test_bees = dataset_size_test(run_time = 10, API_KEY = API_KEY,number_of_reps=10)
    plotter.generate_plot_both(size_test_ants, size_test_bees, "Different dataset sizes", "Number of addresses","Distance [km]")

    #----------------------------------------#
    #--Test impact of number of ants on ACO--#
    #----------------------------------------#

    tester= Tester(filename="data_50", API_KEY=API_KEY)
    tester.test_number_of_ants(run_time=10, number_of_reps=10)
    plotter.generate_plot_one("ACO", tester.ant_results, "Number of ants", "Number of ants", "Distance [km]"),

    #-------------------------------------------#
    #--Test impact of evaporation rates on ACO--#
    #-------------------------------------------#

    tester = Tester(filename="data_50", API_KEY=API_KEY)
    tester.test_evaporation_rates(run_time=10)
    plotter.generate_plot_one("ACO", tester.ant_results, "Evaporation rates", "Evaporation rate", "Distance [km]")

    #------------------------------------#
    #--Test impact of bee counts on BCO--#
    #------------------------------------#

    tester = Tester(filename="data_50", API_KEY=API_KEY)
    tester.test_bee_count(run_time=10, number_of_reps=10)
    plotter.generate_plot_one("BCO", tester.bee_results, "Number of bees", "Number of bees", "Distance [km]")

    # --------------------------------#
    # --Test impact of limits on BCO--#
    # --------------------------------#

    tester = Tester(filename="data_50", API_KEY=API_KEY)
    tester.test_limit(run_time=10, number_of_reps=10)
    plotter.generate_plot_one("BCO", tester.bee_results, "Limits", "Limit", "Distance [km]")

    # ----------------------------#
    # --Show route on small data--#
    # ----------------------------#
    tester = Tester(filename="data_8", API_KEY=API_KEY)
    tester.run_test(run_time=10, verbose=True)
