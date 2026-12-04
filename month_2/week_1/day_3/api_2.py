import requests
base_url = "https://pokeapi.co/api/v2"

def get_pokemon_data(name):
    url = f"{base_url}/pokemon/{name}"
    response = requests.get(url)
    if response.status_code == 200:
        print(f"Successfully retrieved!!!")
        data = response.json()
        return data
    else:
        print(f"Failed to retrieve data for {name}. Status code: {response.status_code}")
        return None

name = "Typhlosion"
pokemon_info = get_pokemon_data(name)

if pokemon_info:
    print(f"Name: {pokemon_info['name']}")
    print(f"Height: {pokemon_info['height']}")
    print(f"Weight: {pokemon_info['weight']}")
    print(f"Base Experience: {pokemon_info['base_experience']}")
    print("Abilities:")
    for ability in pokemon_info['abilities']:
        print(f"- {ability['ability']['name']}")