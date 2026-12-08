import sqlite3
from api_weather import weather_row

connect = sqlite3.connect("C:\\Dev\\Projects\\python_learning\\month_2\\week_1\\day_6\\weekly_capstone\\flet+py+flet\\weather_sql_data.db")
cursor = connect.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS weather(
    datetime TEXT PRIMARY KEY,
    tempmax REAL,
    tempmin REAL,
    temp REAL,
    feelslikemax REAL,
    feelslikemin REAL,
    feelslike REAL,
    humidity REAL,
    precip REAL,
    precipprob REAL,
    snowdepth REAL,
    windgust REAL,
    windspeed  REAL,
    winddir  REAL,
    pressure REAL,
    cloudcover  REAL,
    visibility  REAL,
    conditions  REAL,
    icon  REAL
    )
""")
connect.commit()

def insert_weather_data():
    for item in weather_row:
        cursor.execute("""INSERT OR REPLACE INTO weather
            (datetime, tempmax, tempmin, temp, feelslikemax, feelslikemin, feelslike, humidity, precip, precipprob, snowdepth, windgust, windspeed, winddir, pressure, cloudcover, visibility, conditions, icon)
            VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",(item[:19]))
    connect.commit()
    cursor.execute("SELECT * FROM weather")
    data = cursor.fetchall()
    print(len(data))
    print("succsess")

insert_weather_data()