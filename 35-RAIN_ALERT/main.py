import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("weather_api_key")
Endpoint="http://api.openweathermap.org/data/2.5/forecast"

weather_params={
    "lat":12.976750,
    "lon":77.575279,
    "appid":api_key,
    "cnt":4,
}

import requests
response=requests.get(Endpoint, params= weather_params)
response.raise_for_status()
print(response.status_code)
weather_data=response.json()
#print(weather_data["list"][0]["weather"][0]["id"])
will_rain=False
for hour_data in weather_data["list"]:
    condition_code=hour_data["weather"][0]["id"]
    if int(condition_code)<700:
        will_rain=True
if will_rain:
    print("bring an umbrella")