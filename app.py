from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv
import requests
import os
import openai

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("weather.html")

@app.route('/weather', methods=['GET'])
def weather():
    lat = request.args.get("lat")
    lon = request.args.get("lon")

    if not lat or not lon:
        return jsonify({"error": "Latitude and longitude are required"}), 400

    try:
        lat = float(lat)
        lon = float(lon)
    except ValueError:
        return jsonify({"error": "Latitude and longitude must be numbers"}), 400

    if not (-90 <= lat <= 90) or not (-180 <= lon <= 180):
        return jsonify({"error": "Invalid latitude or longitude values"}), 400

    # Call Open-Meteo API
    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"

    response = requests.get(weather_url)
    if response.status_code != 200:
        return jsonify({"error": "Failed to fetch weather data"}), 500

    data = response.json()

    current_weather = data.get("current_weather")
    if not current_weather:
        return jsonify({"error": "Weather data not available"}), 500

    temperature = current_weather.get("temperature")

    # Create prompt for LLM
    prompt = f"""
    The current weather data for location ({lat}, {lon}) is:
    {current_weather}

    Write a short, friendly, human-readable weather report (2-3 sentences).
    """

    llm_report = "LLM not configured"

    if openai.api_key:
        try:
            completion = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a weather reporter."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=120,
                temperature=0.2
            )

            llm_report = completion.choices[0].message.content.strip()

        except Exception as e:
            llm_report = f"LLM error: {str(e)}"

    return jsonify({
        "latitude": lat,
        "longitude": lon,
        "temperature": temperature,
        "unit": "Celsius",
        "raw_data": current_weather,
        "weather_report": llm_report
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
