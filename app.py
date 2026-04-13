import tkinter as tk
from tkinter import messagebox
import urllib.request
import urllib.parse
import json
from datetime import datetime

# ==============================
# CONFIG
# ==============================
API_KEY = "ac37a032889e4ce419903eadd72102e1"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

# ==============================
# COLORS (theme)
# ==============================
DARK_BG = "#1e1e2f"
LIGHT_BG = "#f2f2f2"
ACCENT = "#4dd0e1"
TEXT_DARK = "#ffffff"
TEXT_LIGHT = "#111111"

# ==============================
# WEATHER FUNCTIONS
# ==============================
def get_weather(city):
    try:
        params = {"q": city, "appid": API_KEY, "units": "metric"}
        url = BASE_URL + "?" + urllib.parse.urlencode(params)

        response = urllib.request.urlopen(url)
        data = json.loads(response.read().decode())

        if str(data["cod"]) != "200":
            return None, "City not found"

        return {
            "city": city,
            "temp": data["main"]["temp"],
            "desc": data["weather"][0]["description"],
            "humidity": data["main"]["humidity"],
            "wind": data["wind"]["speed"],
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }, None

    except Exception as e:
        return None, str(e)


def get_forecast(city):
    try:
        params = {"q": city, "appid": API_KEY, "units": "metric"}
        url = FORECAST_URL + "?" + urllib.parse.urlencode(params)

        response = urllib.request.urlopen(url)
        data = json.loads(response.read().decode())

        if str(data["cod"]) != "200":
            return None

        # take one forecast per day (simplified)
        forecast = []
        for i in range(0, len(data["list"]), 8):
            item = data["list"][i]
            forecast.append(f"{item['dt_txt'].split()[0]}: {item['main']['temp']}°C")

        return forecast

    except:
        return None

# ==============================
# APP
# ==============================
class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather App 🌤️")
        self.root.geometry("450x600")

        self.dark_mode = True

        self.set_theme()

        # Title
        self.title = tk.Label(root, text="🌤️ Weather App", font=("Arial", 20, "bold"), bg=self.bg, fg=ACCENT)
        self.title.pack(pady=15)

        # Entry
        self.entry = tk.Entry(root, font=("Arial", 14))
        self.entry.pack(pady=10)
        self.entry.bind("<KeyRelease>", self.suggest_city)

        # Suggest label
        self.suggest = tk.Label(root, text="", bg=self.bg, fg=ACCENT)
        self.suggest.pack()

        # Buttons
        self.btn = tk.Button(root, text="Get Weather", bg=ACCENT, command=self.show_weather)
        self.btn.pack(pady=5)

        self.btn_forecast = tk.Button(root, text="5-Day Forecast", bg="#6c5ce7", command=self.show_forecast)
        self.btn_forecast.pack(pady=5)

        self.toggle = tk.Button(root, text="Toggle Theme", command=self.toggle_theme)
        self.toggle.pack(pady=5)

        # Result
        self.result = tk.Label(root, text="", justify="left", bg=self.bg, fg=self.fg)
        self.result.pack(pady=20)

    # ==============================
    def set_theme(self):
        if self.dark_mode:
            self.bg = DARK_BG
            self.fg = TEXT_DARK
        else:
            self.bg = LIGHT_BG
            self.fg = TEXT_LIGHT

        self.root.configure(bg=self.bg)

    def toggle_theme(self):
        self.dark_mode = not self.dark_mode
        self.set_theme()
        self.root.destroy()
        root = tk.Tk()
        WeatherApp(root)
        root.mainloop()

    # ==============================
    def suggest_city(self, event):
        city = self.entry.get().strip()
        if city:
            self.suggest.config(text=f"Try: {city.title()}")
        else:
            self.suggest.config(text="")

    # ==============================
    def show_weather(self):
        city = self.entry.get().strip()

        if not city:
            messagebox.showerror("Error", "Enter city")
            return

        data, error = get_weather(city)

        if error:
            messagebox.showerror("Error", error)
            return

        text = f"""
📍 City: {data['city']}
🌡️ Temp: {data['temp']}°C
☁️ Desc: {data['desc']}
💧 Humidity: {data['humidity']}%
🌬️ Wind: {data['wind']} m/s
🕒 Time: {data['time']}
        """

        self.result.config(text=text)

    # ==============================
    def show_forecast(self):
        city = self.entry.get().strip()

        if not city:
            messagebox.showerror("Error", "Enter city")
            return

        forecast = get_forecast(city)

        if not forecast:
            messagebox.showerror("Error", "Forecast not available")
            return

        self.result.config(text="\n".join(forecast))

# ==============================
if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()
