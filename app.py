from flask import Flask, request, render_template
import requests
import os
from dotenv import load_dotenv

# load variables from .env file
load_dotenv()

app = Flask(__name__)

# read API key from environment
API_KEY = os.getenv("API_KEY")

@app.route("/", methods=["GET", "POST"])
def index():

    weather_data = None

    if request.method == "POST":

        city = request.form.get("city")

        url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}"

        response = requests.get(url)

        weather_data = response.json()

    return render_template("index.html", weather=weather_data)


if __name__ == "__main__":
    app.run(debug=True)