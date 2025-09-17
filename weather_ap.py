import tkinter as tk
from tkinter import messagebox
import requests
import geocoder
from datetime import datetime

# OpenWeatherMap API Key
API_KEY = "21ba6feab45da4557766f14f8114ecb4"

# Get location based on IP
def get_location():
    g = geocoder.ip('me')
    if g.ok:
        return g.latlng
    else:
        return None

# Fetch weather data
def get_weather(lat, lon):
    url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(url)
        return response.json()
    except Exception as e:
        print("Error:", e)
        return None

# Map condition to emoji and background color
def get_icon_and_color(condition):
    condition = condition.lower()
    if "clear" in condition:
        return "☀️", "#FFE082"
    elif "cloud" in condition:
        return "☁️", "#B0BEC5"
    elif "rain" in condition:
        return "🌧️", "#90CAF9"
    elif "thunderstorm" in condition:
        return "⛈️", "#616161"
    elif "drizzle" in condition:
        return "🌦️", "#AED581"
    elif "snow" in condition:
        return "❄️", "#E0F7FA"
    elif "mist" in condition or "fog" in condition:
        return "🌫️", "#CFD8DC"
    else:
        return "🌍", "#FFFFFF"

# Update GUI with weather info
def update_weather():
    location = get_location()
    if location:
        lat, lon = location
        data = get_weather(lat, lon)

        if data and data.get("main"):
            city = data["name"]
            condition = data["weather"][0]["main"]
            temp = data["main"]["temp"]
            humidity = data["main"]["humidity"]

            icon, bg_color = get_icon_and_color(condition)

            # Update text
            city_label.config(text=f"{icon} {city}")
            condition_label.config(text=f"🌦️ Condition: {condition}")
            temp_label.config(text=f"🌡️ Temperature: {temp} °C")
            humidity_label.config(text=f"💧 Humidity: {humidity}%")

            # Update background color dynamically
            root.configure(bg=bg_color)
            for label in [title_label, city_label, condition_label, temp_label, humidity_label, time_label]:
                label.configure(bg=bg_color)

            # Update refresh button background to stand out
            refresh_btn.configure(bg="#00897B", fg="white")

            # Update time label
            update_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            time_label.config(text=f"🕒 Last updated: {update_time}")
        else:
            messagebox.showerror("Error", "Could not fetch weather data.")
    else:
        messagebox.showerror("Error", "Could not determine location.")

# GUI setup
root = tk.Tk()
root.title("Weather Forecast")
root.geometry("400x350")
root.resizable(True, True)

# Default background
default_bg = "#E0F7FA"
root.configure(bg=default_bg)

title_label = tk.Label(root, text="Weather Forecast", font=("Arial", 20, "bold"), bg=default_bg, fg="#00796b")
title_label.pack(pady=10)

city_label = tk.Label(root, font=("Arial", 16), bg=default_bg)
city_label.pack(pady=5)

condition_label = tk.Label(root, font=("Arial", 14), bg=default_bg)
condition_label.pack(pady=5)

temp_label = tk.Label(root, font=("Arial", 14), bg=default_bg)
temp_label.pack(pady=5)

humidity_label = tk.Label(root, font=("Arial", 14), bg=default_bg)
humidity_label.pack(pady=5)

refresh_btn = tk.Button(root, text="🔄 Refresh", font=("Arial", 12), command=update_weather)
refresh_btn.pack(pady=15)

time_label = tk.Label(root, font=("Arial", 10), bg=default_bg, fg="#555")
time_label.pack()

# First fetch
update_weather()

# Run app
root.mainloop()
