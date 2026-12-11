
import requests
from config import API_KEY

city = input("Enter city name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

try:
    response = requests.get(url, timeout=10)
    data = response.json()

    if response.status_code == 200:
        print("\n--- Weather Report ---")
        print("City:", data["name"])
        print("Temperature:", data["main"]["temp"], "°C")
        print("Humidity:", data["main"]["humidity"], "%")
        print("Weather:", data["weather"][0]["description"])

    else:
        print("Error:", data.get("message", "Unable to fetch weather"))

except requests.exceptions.RequestException:
    print("Network error! Please check your internet connection.")
