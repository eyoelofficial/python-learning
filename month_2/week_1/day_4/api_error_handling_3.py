import requests

url = "https://jsonplaceholder.typicode.com/posts"

def get_data():

    payload = {
        "title" : "title of my test project",
        "body" : "body",
        "userId": 1
    }

    response = requests.post(url, json=payload)

    print(f"status code: {response.status_code}")

    data = response.json()
    print(data)

get_data()