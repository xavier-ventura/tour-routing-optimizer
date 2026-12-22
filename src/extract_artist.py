import requests

DEEZER_URL = "https://api.deezer.com/search/artist"
ITUNES_URL = "https://itunes.apple.com/search"


def get_artist_genre(artist_name: str) -> str:
    """Obtiene el género principal desde la API pública de iTunes."""
    params = {"term": artist_name, "entity": "musicArtist", "limit": 1}
    response = requests.get(ITUNES_URL, params=params, timeout=10)
    response.raise_for_status()
    results = response.json().get("results", [])

    if not results:
        return "Unknown"
    return results[0].get("primaryGenreName", "Unknown")


def get_artist_info(artist_name: str) -> dict | None:
    """Obtiene fans, foto y género combinando Deezer e iTunes (sin API key)."""
    params = {"q": artist_name, "limit": 1}
    response = requests.get(DEEZER_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json().get("data", [])

    if not data:
        return None

    artist = data[0]
    return {
        "id": artist.get("id"),
        "name": artist.get("name"),
        "fans": artist.get("nb_fan", 0),
        "genre": get_artist_genre(artist.get("name", artist_name)),
        "picture": artist.get("picture_medium"),
    }