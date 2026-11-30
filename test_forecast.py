from app.forecast_service import get_forecast

data = get_forecast("Jamshedpur")

print(data["cod"])