import  requests

base_url = "https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/Addis%20Ababa,ET?unitGroup=metric"

def get_weather_data():
    response = requests.get(base_url)
    if response.status_code == 200:
        print(f"Successfully retrieved!!!")
        weather_data = response.json()
        return weather_data
    else:
        print(f"Failed to retrieve data. Status code: {response.status_code}")

weather_info = get_weather_data()

if weather_info:
    print(f"resolvedAddress: {weather_info['resolvedAddress']}")
    print(f"timezone: {weather_info['timezone']}")
    print(f"latitude: {weather_info['latitude']}")
    print(f"longitude: {weather_info['longitude']}")
    print(f"date: {weather_info['days'][0]['datetime']}")
    print(f"temperature: {weather_info['days'][0]['tempmax']} / {weather_info['days'][0]['tempmin']} / {weather_info['days'][0]['temp']}")
    print(f"weather: {weather_info['days'][0]['conditions']}")
