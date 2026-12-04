import json, requests

def fetch_data(*, update: bool = False, json_cashe: str, url: str):
    if update:
        json_data = None
    else:
        try:
            with open(json_cashe, "r") as file:
                json_data = json.load(file)
                print("Data loaded from cache.")
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"Error loading cache: {e}.")
            json_data = None

    if json_data is None:
        print("Fetching data from API...")
        json_data = requests.get(url).json()
        with open(json_cashe, "w") as file:
            json.dump(json_data, file)
            print("Data saved to cache.")

    return json_data

url = "https://dummyjson.com/comments"
json_cashe = "C:\\Dev\\Projects\\python_learning\\month_2\\week_1\\day_5\\cache.json"

data: dict = fetch_data(update=False, json_cashe=json_cashe, url=url)

print(f"Data: {data}")
