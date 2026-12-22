import os
import requests
from dotenv import load_dotenv

load_dotenv()

SETLISTFM_URL = "https://api.setlist.fm/rest/1.0/search/setlists"


def get_artist_concerts_in_country(
    artist_name: str, country_code: str = "ES", max_pages: int = 2
) -> list[dict]:
    """Obtiene el histórico de conciertos de un artista en un país (ciudad, recinto y fecha)."""
    api_key = os.getenv("SETLISTFM_API_KEY")
    if not api_key:
        raise ValueError("Falta SETLISTFM_API_KEY en el archivo .env")

    headers = {
        "x-api-key": api_key,
        "Accept": "application/json",
        "Accept-Language": "es",
    }

    concerts = []
    for page in range(1, max_pages + 1):
        params = {
            "artistName": artist_name,
            "countryCode": country_code,
            "p": page,
        }
        response = requests.get(SETLISTFM_URL, headers=headers, params=params, timeout=10)

        # Setlist.fm devuelve 404 si no hay conciertos para esa búsqueda
        if response.status_code == 404:
            break
        response.raise_for_status()

        data = response.json()
        setlists = data.get("setlist", [])
        if not setlists:
            break

        for item in setlists:
            venue = item.get("venue", {})
            city = venue.get("city", {})
            coords = city.get("coords", {})
            concerts.append({
                "date": item.get("eventDate"),
                "tour": item.get("tour", {}).get("name"),
                "venue": venue.get("name"),
                "city": city.get("name"),
                "lat": coords.get("lat"),
                "lng": coords.get("long"),
            })

        # Si ya hemos recuperado todos los resultados, paramos
        total = data.get("total", 0)
        items_per_page = data.get("itemsPerPage", 20)
        if page * items_per_page >= total:
            break

    return concerts