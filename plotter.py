import csv

import matplotlib.pyplot as plt
from pprint import pprint

def write_to_csv(plot_title,algorithm, sizes, bests, means, name_of_results):
    with open("csv_files/" + plot_title+"_"+algorithm+".csv", mode='w', newline='') as csvfile:
        writer = csv.writer(csvfile, delimiter=';')
        writer.writerow([name_of_results, 'Algorytm', 'Najlepszy wynik','Średni wynik'])
        for i, size in enumerate(sizes):
            writer.writerow([size, algorithm,bests[i], means[i]])

def generate_plot_one(algorithm, results_, plot_title,plot_x, plot_y):
    means = {size: sum(result.distance for result in results) / (1000*len(results)) for size, results in results_.items()}

    bests= {size: min(result.distance for result in results) / 1000 for size, results in results_.items()}

    sizes = sorted(means.keys())

    values_avg = [means[size] for size in sizes]
    values_best = [bests[size] for size in sizes]

    write_to_csv(plot_title, algorithm, sizes, values_best, values_avg,plot_x)

    plt.figure(figsize=(10, 6))
    plt.plot(sizes, values_avg, marker='o', label= algorithm + ' Średnia')
    plt.plot(sizes, values_best, marker='o', label= algorithm + ' Najlepszy')

    plt.xlabel(plot_x)
    plt.ylabel(plot_y)
    plt.title(plot_title)

    plt.ticklabel_format(style='plain', axis='y')

    plt.legend()
    plt.grid()
    try:
        plt.savefig("plots/" + plot_title + ".png", format='png', dpi=300, bbox_inches='tight')
    except IOError as e:
        print(f"Error saving plot: {e}")
    finally:
        plt.close()

def generate_plot_both(ant_results, bee_results, plot_title, plot_x, plot_y):
    ant_means = {size: sum(result.distance for result in results) / (1000*len(results)) for size, results in ant_results.items()}
    bee_means = {size: sum(result.distance for result in results) / (1000*len(results)) for size, results in bee_results.items()}

    ant_bests = {size: min(result.distance for result in results) / 1000 for size, results in ant_results.items()}
    bee_bests = {size: min(result.distance for result in results) / 1000 for size, results in bee_results.items()}


    sizes = sorted(ant_means.keys())
    ant_values_avg = [ant_means[size] for size in sizes]
    bee_values_avg = [bee_means[size] for size in sizes]

    ant_values_best = [ant_bests[size] for size in sizes]
    bee_values_best = [bee_bests[size] for size in sizes]

    write_to_csv(plot_title, 'ACO', sizes, ant_values_best, ant_values_avg,"Rozmiar")
    write_to_csv(plot_title, 'BCO', sizes, bee_values_best, bee_values_avg, "Rozmiar")

    plt.figure(figsize=(10, 6))
    plt.plot(sizes, ant_values_avg, marker='o', label='ACO Średnia')
    plt.plot(sizes, bee_values_avg, marker='o', label='BCO Średnia')
    plt.plot(sizes, ant_values_best, marker='o', label='ACO Najlepszy')
    plt.plot(sizes, bee_values_best, marker='o', label='BCO Najlepszy')

    plt.xlabel(plot_x)
    plt.ylabel(plot_y)
    plt.title(plot_title)

    plt.ticklabel_format(style='plain', axis='y')

    plt.legend()
    plt.grid()
    try:
        plt.savefig("plots/" + plot_title+".png", format='png', dpi=300, bbox_inches='tight')
    except IOError as e:
        print(f"Error saving plot: {e}")
    finally:
        plt.close()