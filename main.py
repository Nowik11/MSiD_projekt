from pprint import pprint
import googlemaps
import os
from dotenv import load_dotenv

if __name__ == "__main__":

    load_dotenv()

    use_time = False

    API_KEY = os.getenv("GOOGLE_API_KEY")
    google_maps = googlemaps.Client(key=API_KEY)

    address_list = ["N-Park, Maślicka 216, 54-104 Wrocław", "Wybrzeże Stanisława Wyspiańskiego 7/8, 50-370 Wrocław","Stary Rynek 25/29, 61-777 Poznań","Gdańska 13, 82-500 Kwidzyn","Bałtycka 4, 84-150 Hel"
                    "Plac Brama Portowa 2, 70-001 Szczecin","Pariser Platz, 10117 Berlin, Niemcy"]

    # noinspection PyUnresolvedReferences
    distance_matrix = google_maps.distance_matrix(address_list,address_list)


    #here we get formated data,
    normalized_matrix = [[distance["duration"]["value"] if use_time else distance["distance"]["value"] for distance in distances["elements"]] for distances in distance_matrix["rows"]  ]
    problem_size = len(address_list)

    #pprint(normalized_matrix)



