import customtkinter as ctk

from weather_service import get_weather

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class WeatherApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Weather Dashboard")
        self.geometry("1000x700")

        # Header
        title = ctk.CTkLabel(
            self,
            text="Weather Dashboard",
            font=("Arial", 36, "bold")
        )
        title.pack(pady=20)

        # Search section
        search_frame = ctk.CTkFrame(self)
        search_frame.pack(pady=10)

        self.city_entry = ctk.CTkEntry(
            search_frame,
            width=300,
            placeholder_text="Enter City Name"
        )
        self.city_entry.pack(side="left", padx=10, pady=10)

        self.search_button = ctk.CTkButton(
            search_frame,
            text="Search",
            command=self.search_weather
        )
        self.search_button.pack(side="left", padx=10)

        # Weather Card
        self.weather_card = ctk.CTkFrame(
            self,
            width=700,
            height=250,
            corner_radius=20
        )
        self.weather_card.pack(pady=20)

        # Temperature
        self.temp_label = ctk.CTkLabel(
            self.weather_card,
            text="--°C",
            font=("Arial", 72, "bold")
        )
        self.temp_label.pack(pady=(20, 5))

        # City
        self.city_label = ctk.CTkLabel(
            self.weather_card,
            text="Search a city",
            font=("Arial", 24)
        )
        self.city_label.pack()

        # Condition
        self.condition_label = ctk.CTkLabel(
            self.weather_card,
            text="",
            font=("Arial", 18)
        )
        self.condition_label.pack(pady=10)

        # Stats
        self.stats_label = ctk.CTkLabel(
            self.weather_card,
            text="",
            font=("Arial", 16),
            justify="left"
        )
        self.stats_label.pack(pady=15)

    def search_weather(self):
        city = self.city_entry.get()

        data = get_weather(city)

        if data.get("cod") != 200:
            self.city_label.configure(text="City not found")
            self.temp_label.configure(text="--°C")
            self.condition_label.configure(text="")
            self.stats_label.configure(text="")
            return

        self.temp_label.configure(
            text=f"{round(data['main']['temp'])}°C"
        )

        self.city_label.configure(
            text=f"{data['name']}, {data['sys']['country']}"
        )

        self.condition_label.configure(
            text=data['weather'][0]['description'].title()
        )

        stats = (
            f"Humidity: {data['main']['humidity']}%\n"
            f"Wind Speed: {data['wind']['speed']} m/s\n"
            f"Pressure: {data['main']['pressure']} hPa\n"
            f"Visibility: {data['visibility']/1000:.1f} km"
        )

        self.stats_label.configure(text=stats)


if __name__ == "__main__":
    app = WeatherApp()
    app.mainloop()