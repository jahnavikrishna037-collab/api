from flask import Flask, request
from weather_api import get_weather

app = Flask(__name__)

@app.route("/")
def home():
    city = request.args.get("city")

    if city:
        data = get_weather(city)
        return str(data)

    return "Use ?city=Chennai"

app.run(debug=True)
