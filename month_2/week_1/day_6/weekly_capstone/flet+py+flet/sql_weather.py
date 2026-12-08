import sqlite3
import api_weather as aw

connect = sqlite3.connect("C:\\Dev\\Projects\\python_learning\\month_2\\week_1\\day_6\\weekly_capstone\\flet+py+flet\\weather_sql_data.db")
cursor = connect.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS weather(
    datetime TEXT,
    tempmax TEXT,
    tempmin TEXT,
    temp TEXT,
    feelslikemax TEXT,
    feelslikemin TEXT,
    feelslike TEXT,
    humidity TEXT,
    precip TEXT,
    precipprob TEXT,
    snowdepth TEXT,
    windgust TEXT,
    windspeed  TEXT,
    winddir  TEXT,
    pressure TEXT,
    cloudcover  TEXT,
    visibility  TEXT,
    conditions  TEXT,
    icon  TEXT
    )
""")
connect.commit()

def insert_weather_data():
    cursor.execute("""INSERT INTO weather
        (datetime, tempmax, tempmin, temp, feelslikemax, feelslikemin, feelslike, humidity, precip, precipprob, snowdepth, windgust, windspeed, winddir, pressure, cloudcover, visibility, conditions, icon)
        VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",(aw.datetime_value, aw.tempmax_value, aw.tempmin_value, aw.temp_value, aw.feelslikemax_value, aw.feelslikemin_value, aw.feelslike_value, aw.humidity_value, aw.precip_value, aw.precipprob_value, aw.snowdepth_value, aw.windgust_value, aw.windspeed_value, aw.winddir_value, aw.pressure_value, aw.cloudcover_value, aw.visibility_value, aw.conditions_value, aw.icon_value))
    connect.commit()
    data = cursor.fetchall()
    print("succsess")
    print(data)

insert_weather_data()