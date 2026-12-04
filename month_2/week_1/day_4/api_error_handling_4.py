import requests
url = "https://httpbin.org/delay/3"
#httpbin.org/delay/3 is a test API that simulates a delay of 3 seconds before responding. This can be useful for testing timeout handling in your code.
try:
    response = requests.get(url, timeout=4)
    response.raise_for_status()  # Raise an exception for HTTP errors
    print(f"status code: {response.status_code}")
except requests.exceptions.Timeout:
    print("Request timed out.")
except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")