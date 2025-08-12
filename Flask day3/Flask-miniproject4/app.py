from flask import Flask, render_template

app = Flask(__name__)

@app.route("/weather")
def weather():
    # Example weather data
    weather_info = {
        "city": "Mumbai",
        "temperature": 32,
        "condition": "Sunny",
        "icon": "sun.png",
        "temperatures_last_week": [30, 32, 31, 33, 29, 28, 34]
    }
    return render_template("weather.html", weather=weather_info)

if __name__ == "__main__":
    app.run(debug=True)
