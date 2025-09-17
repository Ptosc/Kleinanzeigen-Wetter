import requests, os
from dotenv import load_dotenv
from geopy.geocoders import Nominatim
# api key laden
load_dotenv()
api_key = os.getenv("OPENWEATHER_KEY")
def main():
    print()    
    ort = input("------> Ort: ")
    while True:
        try:
            stil = int(input(
                """
                _____ Wähle einen Stil _____
                        1 Klassisch
                        2 Verspielt
                        3 Retro
                        4 Orakel
                ----------------------------
                 Stil✨: """))
            if 1 <= stil <= 4:
                break
            else:
                print("Bitte gib eine Zahl von 1 bis 4 ein.")
        except ValueError:
            print("\nDie Eingabe muss eine Zahl sein!")
    print(get_weather_data(ort, stil))

def get_weather_data(ort, stil):
    geolocator = Nominatim(user_agent="mein_wetter_app")
    location = geolocator.geocode(str(ort))
    b = location.latitude
    l = location.longitude

    url = f"https://api.openweathermap.org/data/2.5/weather?lat={b}&lon={l}&lang=de&appid={api_key}"
    response = requests.get(url)
    o = response.json()

    if response.status_code != 200:
        print(f"Wetterdaten konnten nicht abgerufen werden. \nStatus code: {response.status_code}")
    else:
        grad_celsius = o["main"]["temp"]- 273.15
        grad_celsius = o["main"]["temp"] - 273.15
        gefuehlt_c = o["main"]["feels_like"] - 273.15
        luftdruck = o["main"]["pressure"]
        sicht_km = o["visibility"] / 1000 if "visibility" in o else "N/A"
        wind_speed = o["wind"]["speed"]
        wind_gust = o["wind"].get("gust", "keine Daten")
        wind_deg = o["wind"]["deg"]

        # Wetter-Icons für „Orakel-Stil“
        wetter_icon = {
            "clear": "☀",
            "clouds": "☁",
            "rain": "☂",
            "drizzle": "☔",
            "thunderstorm": "⚡",
            "snow": "❄",
            "mist": "≈"
        }
        icon_key = o['weather'][0]['main'].lower()
        icon = wetter_icon.get(icon_key, "?")

        if stil == 1:
            return f"""
🌍 WETTER IN {o['name']}

🌡  Temperatur: {grad_celsius:5.1f} °C     🤗 Gefühlt: {gefuehlt_c:5.1f} °C
💧  Feuchtigkeit: {o['main']['humidity']:3d}%     🏔  Druck: {luftdruck} hPa
👀  Sichtweite: {sicht_km:5.1f} km
💨  Wind: {wind_speed:4.1f} m/s → {wind_deg:3d}°    🌬  Böen: {wind_gust} m/s
{icon}  {o['weather'][0]['description'].capitalize()}

🗺  Koordinaten: {b:6.3f}°, {l:6.3f}°
─────────────────────────────
Bleib trocken oder genieße die Sonne!
"""
        elif stil == 2:
            return f"""
      ✨✧･ﾟ: *✧･ﾟ:*  Wetterzauber in {o['name']}  *:･ﾟ✧*:･ﾟ✨

        {icon}  {o['weather'][0]['description'].capitalize()}  {icon}

  🌡  Temperatur: {grad_celsius:5.1f} °C     🤗 Gefühlt: {gefuehlt_c:5.1f} °C
  💧  Luftfeuchtigkeit: {o['main']['humidity']:3d}%     🏔  Druck: {luftdruck} hPa
  👀  Sichtweite: {sicht_km:5.1f} km

  💨  Wind: {wind_speed:4.1f} m/s → {wind_deg:3d}°     🌬  Böen: {wind_gust} m/s

      ✦   ✧   ✦       ✧       ✦   ✧
    ✧       ~~~ Wellen & Wolken ~~~       ✦
  ✦   ✧       ✦           ✧       ✦

  🗺  Koordinaten: {b:6.3f}°, {l:6.3f}°  
      ✨ Möge der Himmel mit dir tanzen! ✨
"""
        elif stil == 3:
            return f"""
★彡  W E T T E R  I N  {o['name']}  彡★

🌡 Temp: {grad_celsius:5.1f} °C    🤗 Gefühlt: {gefuehlt_c:5.1f} °C
💧 Feuchtigkeit: {o['main']['humidity']:3d}%    🏔 Druck: {luftdruck} hPa
👀 Sichtweite: {sicht_km:5.1f} km
💨 Wind: {wind_speed:4.1f} m/s → {wind_deg:3d}°    🌬 Böen: {wind_gust} m/s
{icon}  {o['weather'][0]['description'].capitalize()}

╭────────────────────────╮
│ 🗺 Koordinaten: {b:6.3f}°, {l:6.3f}° 
╰────────────────────────╯

✧･ﾟ: *✧･ﾟ:*  Stay dry, stay cozy!  *:･ﾟ✧*:･ﾟ✧
"""
        else:
            return f"""
🔮 W E T T E R O R A K E L 🔮

{icon} Heute: {o['weather'][0]['description'].capitalize()} {icon}

🌡 Temp: {grad_celsius:5.1f} °C    🤗 Gefühlt: {gefuehlt_c:5.1f} °C
💧 Feuchtigkeit: {o['main']['humidity']:3d}%    🏔 Druck: {luftdruck} hPa
👀 Sichtweite: {sicht_km:5.1f} km
💨 Wind: {wind_speed:4.1f} m/s → {wind_deg:3d}°    🌬 Böen: {wind_gust} m/s

🗺 Koordinaten: {b:6.3f}°, {l:6.3f}°

✦ ✧ ~ Das Orakel spricht: Lass die Elemente dein Herz erleuchten! ~ ✧ ✦
☀   ☁   ☂   ⚡   ❄   ≈   🌈   🌬
"""
        
if __name__ == "__main__":
    main()