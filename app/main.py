import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("API_KEY")
print("Loaded API Key:", API_KEY)


def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    data = response.json()

    print("\nWeather Data Received:")
    print(data)


def main():
    print("Welcome to Weather Dashboard!")
    city = input("Enter city name: ")
    get_weather(city)


if __name__ == "__main__":
    main()