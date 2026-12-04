import requests

url = "https://api.x.com/2/user/by/username/TechwithTimm"
Token = ""

headers = {
    "Authorization": f"Bearer {Token}"
}

response = requests.get(url, headers=headers)

print(f"status code: {response.status_code}")
print(f"URL: {response.url}")

try:
    data = response.json()
    print(data)
except ValueError:
    print("Response content is not valid JSON.")
    print(f"{response.text}")