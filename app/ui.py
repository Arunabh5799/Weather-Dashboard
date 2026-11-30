import customtkinter as ctk

from weather_service import get_weather
from forecast_service import get_forecast

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class WeatherApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Weather Dashboard")
        self.geometry("1200x850")

        # =========================
        # HEADER
        # =========================

        title = ctk.CTkLabel(
            self,
            text="Weather Dashboard",
            font=("Arial", 36, "bold")
        )
        title.pack(pady=20)

        # =========================
        # SEARCH SECTION
        # =========================

        search_frame = ctk.CTkFrame(self)
        search_frame.pack(pady=10)

        self.city_entry = ctk.CTkEntry(
            search_frame,
            width=500,
            placeholder_text="Enter City Name"
        )
        self.city_entry.pack(side="left", padx=10, pady=10)

        self.search_button = ctk.CTkButton(
            search_frame,
            text="Search",
            width=250,
            command=self.search_weather
        )
        self.search_button.pack(side="left", padx=10)

        # =========================
        # MAIN WEATHER CARD
        # =========================

        self.weather_card = ctk.CTkFrame(
            self,
            width=900,
            height=250,
            corner_radius=20
        )
        self.weather_card.pack(pady=20)

        self.temp_label = ctk.CTkLabel(
            self.weather_card,
            text="--°C",
            font=("Arial", 72, "bold")
        )
        self.temp_label.pack(pady=(20, 5))

        self.city_label = ctk.CTkLabel(
            self.weather_card,
            text="Search a city",
            font=("Arial", 30)
        )
        self.city_label.pack()

        self.condition_label = ctk.CTkLabel(
            self.weather_card,
            text="",
            font=("Arial", 20)
        )
        self.condition_label.pack(pady=10)

        # =========================
        # STATS SECTION
        # =========================

        self.stats_frame = ctk.CTkFrame(self)
        self.stats_frame.pack(pady=10)

        self.humidity_card = ctk.CTkLabel(
            self.stats_frame,
            text="💧\nHumidity\n--%",
            width=200,
            height=120,
            font=("Arial", 18)
        )
        self.humidity_card.grid(row=0, column=0, padx=15, pady=10)

        self.wind_card = ctk.CTkLabel(
            self.stats_frame,
            text="🌬\nWind\n-- m/s",
            width=200,
            height=120,
            font=("Arial", 18)
        )
        self.wind_card.grid(row=0, column=1, padx=15, pady=10)

        self.pressure_card = ctk.CTkLabel(
            self.stats_frame,
            text="📊\nPressure\n-- hPa",
            width=200,
            height=120,
            font=("Arial", 18)
        )
        self.pressure_card.grid(row=0, column=2, padx=15, pady=10)

        self.visibility_card = ctk.CTkLabel(
            self.stats_frame,
            text="👁\nVisibility\n-- km",
            width=200,
            height=120,
            font=("Arial", 18)
        )
        self.visibility_card.grid(row=0, column=3, padx=15, pady=10)

        # =========================
        # FORECAST TITLE
        # =========================

        self.forecast_title = ctk.CTkLabel(
            self,
            text="5-Day Forecast",
            font=("Arial", 24, "bold")
        )
        self.forecast_title.pack(pady=(20, 10))

        # =========================
        # FORECAST CARDS
        # =========================

        self.forecast_frame = ctk.CTkFrame(self)
        self.forecast_frame.pack(pady=10)

        self.forecast_cards = []

        for i in range(5):
            card = ctk.CTkLabel(
                self.forecast_frame,
                text="Day\n--°C",
                width=180,
                height=120,
                font=("Arial", 18)
            )

            card.grid(row=0, column=i, padx=10, pady=10)

            self.forecast_cards.append(card)

    # ======================================
    # SEARCH WEATHER
    # ======================================

    def search_weather(self):

        city = self.city_entry.get()

        data = get_weather(city)
        forecast_data = get_forecast(city)

        if data.get("cod") != 200:
            self.city_label.configure(text="City Not Found")
            self.temp_label.configure(text="--°C")
            self.condition_label.configure(text="")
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

        self.humidity_card.configure(
            text=f"💧\nHumidity\n{data['main']['humidity']}%"
        )

        self.wind_card.configure(
            text=f"🌬\nWind\n{data['wind']['speed']} m/s"
        )

        self.pressure_card.configure(
            text=f"📊\nPressure\n{data['main']['pressure']} hPa"
        )

        self.visibility_card.configure(
            text=f"👁\nVisibility\n{data['visibility']/1000:.1f} km"
        )

        forecast_list = forecast_data["list"]

        indexes = [0, 8, 16, 24, 32]

        for i, index in enumerate(indexes):

            item = forecast_list[index]

            temp = round(item["main"]["temp"])

            day = item["dt_txt"][:10]

            self.forecast_cards[i].configure(
                text=f"{day}\n{temp}°C"
            )


if __name__ == "__main__":
    app = WeatherApp()
    app.mainloop()