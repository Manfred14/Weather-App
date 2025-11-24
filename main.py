import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import requests
from src.api import get_current_weather
import sys
import os

weather_bg = {
    "Clear": "#FFD700",  # Sunny - gold
    "Clouds": "#B0C4DE",  # Cloudy - light steel blue
    "Rain": "#87CEFA",  # Rainy - light sky blue
    "Drizzle": "#87CEFA",
    "Thunderstorm": "#778899",  # Storm - gray
    "Snow": "#ADD8E6",  # Snow - light blue
    "Mist": "#F5F5F5",  # Mist/fog - light gray
}


def show_weather():
    city = city_entry.get()
    data = get_current_weather(city)

    if data:
        temp = data['main']['temp']
        desc = data['weather'][0]['description'].title()
        main_condition = data['weather'][0]['main']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        icon_code = data['weather'][0]['icon']

        weather_label.config(
            text=f"{city}\n{temp}°C\n{desc}\nHumidity: {humidity}%\nWind: {wind_speed} m/s"
        )

        icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
        response = requests.get(icon_url, stream=True)
        if response.status_code == 200:
            img_data = response.raw
            img = Image.open(img_data).resize((200, 200))
            icon_img = ImageTk.PhotoImage(img)
            icon_label.config(image=icon_img)
            icon_label.image = icon_img
        else:
            icon_label.config(image="")

        bg_color = weather_bg.get(main_condition, "#87CEEB")  # default sky blue
        root.config(bg=bg_color)
        city_label.config(bg=bg_color)
        weather_label.config(bg=bg_color)
        icon_label.config(bg=bg_color)
    else:
        messagebox.showerror("Error", "City not found or API error")


root = tk.Tk()
root.title("Weather App")
root.geometry("500x600")
root.resizable(True, True)

city_label = tk.Label(root, text="Enter city:", font=("Arial", 12))
city_label.pack(pady=10)

city_entry = tk.Entry(root, font=("Arial", 12))
city_entry.pack(pady=5)

tk.Button(root, text="Get Weather", command=show_weather, font=("Arial", 12)).pack(pady=10)

weather_label = tk.Label(root, text="", font=("Arial", 12), justify="center")
weather_label.pack(pady=10)

icon_label = tk.Label(root)
icon_label.pack()

root.config(bg="#87CEEB")
city_label.config(bg="#87CEEB")
weather_label.config(bg="#87CEEB")
icon_label.config(bg="#87CEEB")

if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
else:
    base_path = os.path.abspath(".")

icon_path = os.path.join(base_path, "cloud_icon.ico")
root.iconbitmap(icon_path)

root.mainloop()
