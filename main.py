import requests, sys, os
from dotenv import load_dotenv
from weather.weather import get_weather_data

# API-Key laden
load_dotenv()
ads_key = os.getenv("ADS_KEY")
if not ads_key:
    print("❌ Fehler: API-Key nicht gefunden! Bitte .env prüfen")
    sys.exit(1)

# Wetter-Cache, damit nicht jedes Mal die API abgefragt wird
wetter_cache = {}

def main():
    suchbegriff = input("Suchbegriff: ")
    limit = input("Limit: ")
    response = get_data(suchbegriff, limit)
    auflistung(response)

def get_data(suchbegriff, limit):
    url = f"https://api.kleinanzeigen-agent.de/ads/v1/kleinanzeigen/search?query={suchbegriff}&limit={limit}" 
    headers = {
        "ads_key": ads_key,
        "Content-Type": "application/json"
    }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print("❌ Etwas ist schiefgelaufen: ", e)
        sys.exit(1)
    return response

def auflistung(response):
    # ANSI Farben 🎨
    RED = "\033[91m"
    GREEN = "\033[92m"
    CYAN = "\033[96m"
    YELLOW = "\033[93m"
    RESET = "\033[0m"
    BOLD = "\033[1m"

    # JSON absichern
    try:
        o = response.json()
    except ValueError:
        print("❌ Ungültige Antwort von der API")
        return

    if not o.get("success"):
        print("❌ Keine Anzeigen gefunden oder Fehler in API.")
        return

    artikel = 0

    for ad in o["data"]["ads"]:
        artikel += 1

        # Preis
        try:
            preis = f"{ad['price']:.2f}€"
        except (ValueError, TypeError):
            preis = str(ad.get("price", "N/A"))

        # Versandinfo
        if ad.get("shipping"):
            versand = f"{GREEN}✅ Versand möglich{RESET}"
        else:
            versand = f"{RED}🚗 Nur Abholung in {ad['location']['city']}, {ad['location']['state']}{RESET}"

        # Ort
        ort = f"{ad['location']['city']}, {ad['location']['state']}"

        # Wetter abfragen & cache nutzen
        if ort not in wetter_cache:
            wetter_cache[ort] = get_weather_data(ort, stil=3)
        wetter_info = wetter_cache[ort]

        # Nutzerbewertung
        badges = "\n".join(ad["seller"].get("badges_text", ["Keine Bewertungen"]))

        # Beschreibung
        beschreibung = ad.get("description", "Keine Beschreibung vorhanden.")

        # Ausgabe
        print(f"""
{CYAN}{'='*70}{RESET}
{BOLD}{artikel}{RESET}  💰 {YELLOW}{preis}{RESET}  |  {BOLD}{ad['title']}{RESET}
{'-'*70}
{versand}

👤 Nutzerbewertung:
{badges}

📄 Beschreibung:
{beschreibung}

🌦 Wetter am Standort:
{wetter_info}
""")

if __name__ == "__main__":
    main()