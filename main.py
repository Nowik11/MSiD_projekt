import time
import urllib
import googlemaps
import os
from dotenv import load_dotenv

import antColonyOptimization
from beeColonyOptimization import bee_colony_optimization

def get_distance_matrix(api_key: str, addresses: list[str], batch_size: int = 10) -> list[list[int]]:

    gmaps = googlemaps.Client(key=api_key)
    num_addresses = len(addresses)


    matrix = [[0] * num_addresses for _ in range(num_addresses)]

    for i in range(0, num_addresses, batch_size):
        origins = addresses[i:i + batch_size]

        for j in range(0, num_addresses, batch_size):
            destinations = addresses[j:j + batch_size]

            try:
                response = gmaps.distance_matrix(origins, destinations, mode="driving")

                for row_idx, row in enumerate(response.get('rows', [])):
                    for col_idx, element in enumerate(row.get('elements', [])):
                        global_i = i + row_idx
                        global_j = j + col_idx

                        if element.get('status') == 'OK':

                            matrix[global_i][global_j] = element['distance']['value']
                        else:

                            matrix[global_i][global_j] = 9999999

                # Zabezpieczenie przed limitami odpytywania (rate limiting)
                time.sleep(0.1)

                print(f"read batch : ({i},{j}))")

            except Exception as e:
                print(f"Error while reading batch: ({i},{j}): {e}")

    return matrix


def generate_google_maps_links(ordered_addresses: list[str], max_stops: int = 10) -> list[str]:
    if not ordered_addresses:
        return []

    urls = []
    step = max_stops - 1

    for i in range(0, len(ordered_addresses) - 1, step):
        chunk = ordered_addresses[i:i + max_stops]

        if len(chunk) < 2:
            break

        origin = urllib.parse.quote_plus(chunk[0])
        destination = urllib.parse.quote_plus(chunk[-1])

        url = f"https://www.google.com/maps/dir/?api=1&origin={origin}&destination={destination}&travelmode=driving"

        if len(chunk) > 2:
            waypoints_str = "%7C".join([urllib.parse.quote_plus(wp) for wp in chunk[1:-1]])
            url += f"&waypoints={waypoints_str}"

        urls.append(url)

    return urls

if __name__ == "__main__":

    load_dotenv()
    API_KEY = os.getenv("GOOGLE_API_KEY")

    with open("address_list.txt") as f:
        address_list = f.read().splitlines()

    distance_matrix = get_distance_matrix(API_KEY, address_list)

    problem_size = len(address_list)

    #aco_result = antColonyOptimization.optimize(problem_size, distance_matrix, run_time=20)
    aco_result = bee_colony_optimization(problem_size, distance_matrix, run_time=20)

    if aco_result is not None and aco_result.path is not None:
        ordered_addresses = [address_list[i] for i in aco_result.path]
        ordered_addresses.append(address_list[aco_result.path[0]])

        print("Optimized route:")
        for idx, addr in enumerate(ordered_addresses, start=1):
            print(f"{idx}: {addr}")

        print(f"Total length: {aco_result.distance}")

        print("\nGoogle maps links (up to 10 stops per link):")
        links = generate_google_maps_links(ordered_addresses)
        for idx, link in enumerate(links, start=1):
            print(f"route {idx}: {link}")

    else:
        print("No solution found")