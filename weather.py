class DayForecast:
    def __init__(self, data: dict):
        self.date = data.get("date")
        self.temp_min = data.get("temp_min")
        self.temp_max = data.get("temp_max")
        self.description = data.get("description")
        
    def __repr__(self):
        return f"{self.date} | {self.temp_min}°..{self.temp_max}° | {self.description}"
class CityWeather:
    def __init__(self, city: str, api_client: Weather):
        self.city=city
        self._api=api_client
        self._forecast: list[DayForecast]

    def _fetch_7_days(self):
        try:
            raw_data = self._api.get_forecast(city=self.city, days=7)

            self._forecast = [DayForecast(day) for day in raw_data]
        except Exception as e:
            print(f"Ошибка при обращении к API-классу: {e}")
            self._forecast = []

        @property
        def forecast(self) -> list[DayForecast]:
            return self._forecast
        def summary(self) -> str:
            lines = [f"Город: {self.city} прогноз на 7 дней", "-", * 40]
            for i, day in enumerate(self._forecast, 1):
                lines.append(f"День {i}: {day}")
            return "\n".join(lines)