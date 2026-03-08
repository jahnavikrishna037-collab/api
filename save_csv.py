import csv
def save_weather(city,temp,humidity,weather):
    with open("weather_data.csv",'a',newline="")as file:
        writer=csv.writer(file)
        writer.writerow([city,temp,humidity,weather])
