import requests
import random

api_key = "be1d306198caf5fb5c7cc5b48f088da3"
params = {"api_key": api_key}
movie = "https://api.themoviedb.org/3/genre/movie/list"
show = "https://api.themoviedb.org/3/genre/tv/list"


print("Do you want a movie, tv show, or anime?")
choice = input().lower()




########## MOVIE SELECTION ##########

if choice == "movie":    
    genres = requests.get(movie, params=params).json()["genres"]

    # print genres
    for g in genres:
        print(g["name"])

    # make a simple list of names
    genre_names = [g["name"] for g in genres]
    print("What ya feelin?")

    genreChoice = input().title()

    if genreChoice in genre_names:
        # find the matching ID
        for g in genres:
            if g["name"] == genreChoice:
                selected_id = g["id"]
                discover_url = "https://api.themoviedb.org/3/discover/movie"

                discover_params = {
                    "api_key": api_key,
                    "with_genres": selected_id,
                    "sort_by": "popularity.desc",  # most popular first
                    "page": 1                      # first page of results
                }

                response = requests.get(discover_url, params=discover_params).json()
                results = response["results"]

                # pick 5 random movies from this list (or fewer if not enough)
                num_to_pick = min(5, len(results))
                random_movies = random.sample(results, num_to_pick)

                print("\nHere are some popular picks:")
                for movie in random_movies:
                    print("-", movie["title"])
                break


    
########## TV SHOW SELECTION ##########
if choice == "tv" or choice == "show" or choice == "tv show":    
    showGenres = requests.get(show, params=params).json()["genres"]
    print(showGenres)
    # print genres
    for g in showGenres:
        print(g["name"])

    # make a simple list of names
    showGenreNames = [g["name"] for g in showGenres]
    print("What ya feelin?")

    showGenreChoice = input().title()

    if showGenreChoice in showGenreNames:
        # find the matching ID
        for g in showGenres:
            if g["name"] == showGenreChoice:
                selected_id = g["id"]
                discover_url = "https://api.themoviedb.org/3/discover/tv"

                discover_params = {
                    "api_key": api_key,
                    "with_genres": selected_id,
                    "sort_by": "popularity.desc",  # most popular first
                    "page": 1                      # first page of results
                }

                response = requests.get(discover_url, params=discover_params).json()
                results = response["results"]

                # pick 5 random movies from this list (or fewer if not enough)
                num_to_pick = min(5, len(results))
                random_movies = random.sample(results, num_to_pick)

                print("\nHere are some popular picks:")
                for show in random_movies:
                    print("-", show["name"])
                break


########## ANIME SHOW SELECTION ###########
anime_api_key = "0ae1dc12a28c4d344cb672cb4fa6115f"
headers = {"X-MAL-CLIENT-ID": anime_api_key}

if choice == "anime":
    print("Which year and season would you want this anime to be released in?")
    yearPicked = input("Year: ")
    seasonPicked = input("Season (winter, spring, summer, fall): ")
    anime_api = "https://api.myanimelist.net/v2/anime/season/" + yearPicked + "/" + seasonPicked   
    
    anime_list = random.sample(requests.get(anime_api, headers=headers).json()["data"], 5)

    for a in anime_list:
        print("-", a["node"]["title"])



