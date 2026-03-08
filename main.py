from weather_api import get_weather
from save_csv import save_weather
city=input("ENTER THE CITY:")
data=get_weather(city)
if data["cod"]!=200:
    print("city not found")
else:
    temp=data["main"]["temp"]
    humidity=data["main"]["humidity"]
    weather=data["weather"][0]["description"]
    print("Temperature:",temp)
    print("Humidity:",humidity)
    print("Weather:",weather)
    save_weather(city,temp,humidity,weather)

