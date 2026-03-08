import requests

API_KEY = "d191809e80d9c4ce256c00f06c52876f"

def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    return response.json()
