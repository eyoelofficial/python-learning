import requests

url = "https://reqres.in/api/users"
params = {"page": 2}

def get_data():
    response = requests.get(url, params=params)
    print(f"Status code: {response.status_code}")
    print(f"Final Url: {response.url}")
    print(f"Content type: {response.headers.get('Content-Type')}")

    data = response.json()
    print(f"Data: {data}")

get_data()