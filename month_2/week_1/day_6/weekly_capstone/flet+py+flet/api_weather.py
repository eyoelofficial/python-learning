import requests

url = "https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/Addis%20Ababa,ET?unitGroup=metric"

def get_weather_data():
    response = requests.get(url)
    if response.status_code == 200:
        weather_data = response.json()
        return weather_data
    else:
        print(f"failed. {response.status_code}")

weather_info = get_weather_data()

if weather_info:
    print(f"address: {weather_info['address']}")
    for data in weather_info['days']:
        print(len(data))
        datetime_value = data['datetime']
        print(datetime_value)
        tempmax_value = data['tempmax']
        print(tempmax_value)
        tempmin_value = data['tempmin']
        print(tempmin_value)
        temp_value = data['temp']
        print(temp_value)
        feelslikemax_value = data['feelslikemax']
        print(feelslikemax_value)
        feelslikemin_value = data['feelslikemin']
        print(feelslikemin_value)
        feelslike_value = data['feelslike']
        print(feelslike_value)
        humidity_value = data['humidity']
        print(humidity_value)
        precip_value = data['precip']
        print(precip_value)
        precipprob_value = data['precipprob']
        print(precipprob_value)
        snowdepth_value = data['snowdepth']
        print(snowdepth_value)
        windgust_value = data['windgust']
        print(windgust_value)
        windspeed_value = data['windspeed']
        print(windspeed_value)
        winddir_value = data['winddir']
        print(winddir_value)
        pressure_value = data['pressure']
        print(pressure_value)
        cloudcover_value = data['cloudcover']
        print(cloudcover_value)
        visibility_value = data['visibility']
        print(visibility_value)
        conditions_value = data['conditions']
        print(conditions_value)
        icon_value = data['icon']
        print(icon_value)
else:
    print("fuck")