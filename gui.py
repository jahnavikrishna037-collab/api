import tkinter as tk
from weather_api import get_weather

def search():
    city = entry.get()
    data = get_weather(city)

    if data["cod"] != 200:
        label.config(text="City not found")
    else:
        temp = data["main"]["temp"]
        weather = data["weather"][0]["description"]
        label.config(text=f"{temp}°C - {weather}")

window = tk.Tk()
window.title("Weather App")

entry = tk.Entry(window)
entry.pack()

btn = tk.Button(window, text="Search", command=search)
btn.pack()

label = tk.Label(window)
label.pack()

window.mainloop()
