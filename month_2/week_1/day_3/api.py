import requests
base_url = "https://pokeapi.co/api/v2"

def get_pokemon_data(name):
    url = f"{base_url}/pokemon/{name}"
    response = requests.get(url)
    if response.status_code == 200:
        print(f"Successfully retrieved!!!")
    else:
        print(f"Failed to retrieve data for {name}. Status code: {response.status_code}")

name = "pikachu"
get_pokemon_data(name)