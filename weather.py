import requests
from datetime import datetime, timedelta

API = "43ed2bda44cbe70a3c9fab02a855156e"   # ключ вставляешь только здесь, в кавычках


class Weather:
    def get_weather(self, city: str, date: str) -> float:
        date = datetime.strptime(date, "%Y-%m-%d %H:%M")
        now = datetime.now()
        params = {"q": city, "units": "metric", "appid": API}

        # дата в пределах часа от сейчас -> текущая погода
        if abs(date - now) <= timedelta(hours=1):
            r = requests.get("https://api.openweathermap.org/data/2.5/weather",
                             params=params, timeout=10)
            r.raise_for_status()
            return float(r.json()["main"]["temp"])

        # будущее до 5 дней -> прогноз, ближайший 3-часовой слот
        if now < date <= now + timedelta(days=5):
            r = requests.get("https://api.openweathermap.org/data/2.5/forecast",
                             params=params, timeout=10)
            r.raise_for_status()
            target = date.timestamp()
            nearest = min(r.json()["list"], key=lambda x: abs(x["dt"] - target))
            return float(nearest["main"]["temp"])

        raise ValueError("Дата вне диапазона")

    def run(self) -> None:
        city = input("Введите город: ").strip()
        date = input("Введите дату и время (ГГГГ-ММ-ДД ЧЧ:ММ): ").strip()
        try:
            temp = self.get_weather(city, date)
        except ValueError:
            print("Ошибка: дата должна быть в формате ГГГГ-ММ-ДД ЧЧ:ММ и не дальше 5 дней вперёд.")
        except requests.HTTPError as e:
            code = e.response.status_code
            if code == 404:
                print("Ошибка: город не найден.")
            elif code == 401:
                print("Ошибка: ключ неверный или ещё не активирован.")
            else:
                print(f"Ошибка сервера: {code}")
        except requests.RequestException:
            print("Ошибка сети: сервер не ответил.")
        else:
            print(f"Температура в {city} на {date}: {temp} °C")


if __name__ == "__main__":
    Weather().run()
