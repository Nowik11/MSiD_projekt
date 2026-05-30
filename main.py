import os
import pprint

from dotenv import load_dotenv
from tester import Tester, dataset_size_test
import plotter



if __name__ == "__main__":

    load_dotenv()
    API_KEY = os.getenv("GOOGLE_API_KEY")
    '''
    #--------------------------------------------------------------#
    #--Test dataset size with constant runtime on both algorithms--#
    #--------------------------------------------------------------#

    size_test_ants, size_test_bees = dataset_size_test(run_time = 10, API_KEY = API_KEY,number_of_reps=10)
    plotter.generate_plot_both(size_test_ants, size_test_bees, "Porównanie działanie algorytmów dla różnych rozmiarów danych", "Liczba adresów","Dystans [km]")

    #----------------------------------------#
    #--Test impact of number of ants on ACO--#
    #----------------------------------------#

    tester= Tester(filename="data_50", API_KEY=API_KEY)
    tester.test_number_of_ants(run_time=10, number_of_reps=10)
    plotter.generate_plot_one("ACO", tester.ant_results, "Zależność działania ACO od liczby mrówek", "Liczba mrówek ", "Dystans [km]"),

    #-------------------------------------------#
    #--Test impact of evaporation rates on ACO--#
    #-------------------------------------------#

    tester = Tester(filename="data_50", API_KEY=API_KEY)
    tester.test_evaporation_rates(run_time=10)
    plotter.generate_plot_one("ACO", tester.ant_results, "Zależność działania ACO od szybkości parowania feromonów", "Współczynnik parowania", "Dystans [km]")

    #------------------------------------#
    #--Test impact of bee counts on BCO--#
    #------------------------------------#

    tester = Tester(filename="data_50", API_KEY=API_KEY)
    tester.test_bee_count(run_time=10, number_of_reps=10)
    plotter.generate_plot_one("BCO", tester.bee_results, "Zależność działania BCO od liczby pszczół", "Liczba pszczół", "Dystans [km]")

    # --------------------------------#
    # --Test impact of limits on BCO--#
    # --------------------------------#

    tester = Tester(filename="data_50", API_KEY=API_KEY)
    tester.test_limit(run_time=10, number_of_reps=10)
    plotter.generate_plot_one("BCO", tester.bee_results, "Zależność działania BCO od limitu prób ulepszenia rozwiązania", "Limit", "Dystans [km]")
    '''

    # ----------------------------#
    # --Show route on small data--#
    # ----------------------------#
    tester = Tester(filename="data_50", API_KEY=API_KEY)
    tester.run_test(run_time=30, verbose=True)
