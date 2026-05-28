import time
import urllib
import googlemaps
import os

def save_matrix(filename, matrix):
    with open(filename, "w") as f:
        for row in matrix:
            line = " ".join(map(str, row))
            f.write(line + "\n")

def load_matrix(filename):
    matrix = []

    with open(filename, "r") as f:
        for line in f:
            row = list(map(float, line.split()))
            matrix.append(row)

    return matrix

def get_distance_matrix(api_key: str, data_name : str, batch_size: int = 10) -> tuple[list[str], list[list[int]] ]:

    with open('data/' + data_name + '.txt') as f:
        addresses = f.read().splitlines()

    cachePath = 'distance_matrix/matrix_' + data_name + '.matrix'
    if os.path.exists(cachePath):
        return addresses, load_matrix(cachePath)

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

    save_matrix(cachePath, matrix)
    return addresses, matrix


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