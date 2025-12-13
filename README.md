Weather Forecast API (Flask + OpenAI)

This is a simple Flask-based application that fetches current weather data using the Open-Meteo API and optionally generates a human-friendly weather summary using OpenAI.

The application is fully Dockerized and easy to run locally or in containers.

Features

Get real-time weather using latitude & longitude

Generates a short, friendly weather report using OpenAI

REST API built with Flask

Docker & Docker Compose support

Environment-based configuration

Project Structure
.
├── app.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── open_api_key.txt
└── README.md

⚙️ How the Application Works

User provides latitude and longitude

App calls Open-Meteo API to fetch current weather

Weather data is passed to OpenAI (if API key is configured)

API returns:

Temperature

Raw weather data

AI-generated weather summary

API Endpoints
GET /

Loads the main UI page.

http://localhost:8000/

GET /weather

Fetch current weather details.

Query Parameters
Parameter	Type	Required
lat	float	Yes
lon	float	Yes
Example Request
http://localhost:8000/weather?lat=50.4452&lon=-104.6189

Example Response
{
  "latitude": 50.4452,
  "longitude": -104.6189,
  "temperature": 12.5,
  "unit": "Celsius",
  "raw_data": {...},
  "weather_report": "It’s a cool day with light winds. Overall, the weather feels pleasant."
}

Input Validation

Latitude must be between -90 and 90

Longitude must be between -180 and 180

Invalid input returns 400 Bad Request

Environment Variables

The application uses the following environment variable:

OPENAI_API_KEY

Example (from open_api_key.txt):
export OPENAI_API_KEY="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"




Dependencies

Installed via requirements.txt:
Flask
Requests
OpenAI

python-dotenv
Run Using Docker
Build and Start Containers
docker-compose up --build

Access the App
http://localhost:8000
