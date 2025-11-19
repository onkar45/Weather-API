from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
    "http://127.0.0.1:5502",  
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],  
)

API_KEY = "6c2f378469fdf6f868cb8d31e2a5c851"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

class WeatherRequest(BaseModel):
    city: str

class WeatherResponse(BaseModel):
    temperature: float
    humidity: int
    description: str
    wind_speed: float
    icon_url: str

@app.post("/weather", response_model=WeatherResponse)
async def get_weather(request: WeatherRequest):
    city = request.city  
    url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"

    try:
        
        response = requests.get(url)

        if response.status_code != 200:
            raise HTTPException(status_code=response.status_code, detail="City not found or invalid response")
        print("Response Data:", response.text)
        data = response.json()

        if "main" not in data or "weather" not in data:
            raise HTTPException(status_code=500, detail="Invalid data structure received from the API")

        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]
        icon = data["weather"][0]["icon"]
        icon_url = f"http://openweathermap.org/img/wn/{icon}.png"

        return WeatherResponse(
            temperature=temperature,
            humidity=humidity,
            description=description,
            wind_speed=wind_speed,
            icon_url=icon_url
        )

    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Error making request to OpenWeatherMap: {e}")
