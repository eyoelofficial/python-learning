import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

def get_data():
    response = requests.get(url)
    print(f"Status code: {response.status_code}")
    print(f"Content type: {response.headers.get('Content-Type')}")

    data = response.json()
    print(f"Data: {data}")
    print(f"Title: {data['title']}")

get_data()