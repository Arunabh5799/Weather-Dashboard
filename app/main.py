from weather_service import get_weather


def main():
    print("\n🌤 Welcome to Weather Dashboard!")

    city = input("\nEnter city name: ")

    data = get_weather(city)

    if data.get("cod") != 200:
        print("\n❌ Error:", data.get("message"))
        return

    print("\n" + "=" * 40)
    print("🌦 WEATHER REPORT")
    print("=" * 40)

    print(f"📍 City: {data['name']}")
    print(f"🌡 Temperature: {data['main']['temp']}°C")
    print(f"🤗 Feels Like: {data['main']['feels_like']}°C")
    print(f"💧 Humidity: {data['main']['humidity']}%")
    print(f"🌬 Wind Speed: {data['wind']['speed']} m/s")
    print(f"☁ Condition: {data['weather'][0]['description']}")

    print("=" * 40)


if __name__ == "__main__":
    main()