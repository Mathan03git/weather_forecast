import streamlit as st
import requests
import matplotlib.pyplot as plt
import pandas as pd

API_KEY = "57837e0499f125bd5c6b6d26136a7277"

st.set_page_config(page_title="Weather Forecast App", layout="centered")
st.title("🌤️ Weather Forecast Web App")

# Optional email input
email = st.text_input("Enter your email (optional) for updates/alerts:")

# User input for city and units
city = st.text_input("Enter city name:")
unit_choice = st.selectbox("Choose units", ["Celsius", "Fahrenheit"])
units = "metric" if unit_choice == "Celsius" else "imperial"
unit_symbol = "°C" if units == "metric" else "°F"

if st.button("Get Weather") and city:

    # Current weather API
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units={units}"
    response = requests.get(url)
    
    if response.status_code != 200:
        st.error("❌ City not found or API error.")
    else:
        data = response.json()

        # Weather icons mapping
        icon_map = {
            "01d": "☀️", "01n": "🌙",
            "02d": "⛅", "02n": "☁️",
            "03d": "☁️", "03n": "☁️",
            "04d": "☁️", "04n": "☁️",
            "09d": "🌧️", "09n": "🌧️",
            "10d": "🌦️", "10n": "🌧️",
            "11d": "⛈️", "11n": "⛈️",
            "13d": "❄️", "13n": "❄️",
            "50d": "🌫️", "50n": "🌫️"
        }
        icon_code = data["weather"][0]["icon"]
        icon = icon_map.get(icon_code, "")

        
        st.subheader(f"🌍 City: {data['name']}")
        st.write(f"🌡️ Temperature: {data['main']['temp']} {unit_symbol}")
        st.write(f"{icon} Weather: {data['weather'][0]['description']}")
        st.write(f"💧 Humidity: {data['main']['humidity']}%")
        st.write(f"💨 Wind Speed: {data['wind']['speed']} m/s")


        temp = data['main']['temp']
        condition = data['weather'][0]['description'].lower()
        if temp >= 35:
            st.warning("⚠️ High temperature alert!")
        elif temp <= 10:
            st.info("❄️ Low temperature alert!")
        if "rain" in condition or "storm" in condition:
            st.warning("🌧️ Rain/Storm alert!")

    
        forecast_url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units={units}"
        forecast_resp = requests.get(forecast_url)

        if forecast_resp.status_code == 200:
            forecast_data = forecast_resp.json()
            times, temps = [], []
            forecast_table = []

            for item in forecast_data["list"][:8]:  
                icon_code = item["weather"][0]["icon"]
                icon = icon_map.get(icon_code, "")
                forecast_table.append({
                    "Date & Time": item["dt_txt"],
                    "Temp": f"{item['main']['temp']}{unit_symbol}",
                    "Condition": f"{icon} {item['weather'][0]['description']}",
                    "Humidity": f"{item['main']['humidity']}%"
                })
                times.append(item["dt_txt"])
                temps.append(item["main"]["temp"])

            
            df = pd.DataFrame(forecast_table)
            st.subheader("📅 Forecast (~next 24 hours)")
            st.table(df)

            
            fig, ax = plt.subplots()
            ax.plot(times, temps, marker='o', color='orange')
            ax.set_title(f"Temperature Trend for {city} (next 24 hours)")
            ax.set_xlabel("Time")
            ax.set_ylabel(f"Temperature ({unit_symbol})")
            plt.xticks(rotation=45)
            plt.grid(True)
            plt.tight_layout()
            st.pyplot(fig)

        
        if email:
            st.success(f"Thanks! Weather updates can be sent to {email} (functionality can be implemented).")

