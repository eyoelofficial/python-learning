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

def sql_weather_info():
    if weather_info:
        recoreds = []
        for data in weather_info['days']:
            datetime_value = data['datetime']
            tempmax_value = data['tempmax']
            tempmin_value = data['tempmin']
            temp_value = data['temp']
            feelslikemax_value = data['feelslikemax']
            feelslikemax_value = data['feelslikemin']
            feelslike_value = data['feelslike']
            humidity_value = data['humidity']
            precip_value = data['precip']
            precipprob_value = data['precipprob']
            snowdepth_value = data['snowdepth']
            windgust_value = data['windgust']
            windspeed_value = data['windspeed']
            winddir_value = data['winddir']
            pressure_value = data['pressure']
            cloudcover_value = data['cloudcover']
            visibility_value = data['visibility']
            conditions_value = data['conditions']
            icon_value = data['icon']
            list_of_info = [datetime_value, tempmax_value, tempmin_value, temp_value, feelslikemax_value, feelslikemax_value, feelslike_value, humidity_value, precip_value, precipprob_value, snowdepth_value, windgust_value, windspeed_value, winddir_value, pressure_value, cloudcover_value, visibility_value, conditions_value, icon_value]
            recoreds.append(list_of_info)
    return recoreds  
weather_row = sql_weather_info()
