import os
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from dotenv import load_dotenv

load_dotenv()

def get_spotify_client() -> spotipy.Spotify:
    client_id = os.getenv("SPOTIFY_CLIENT_ID")
    client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")

    if not client_id or not client_secret:
        raise ValueError("Faltan SPOTIFY_CLIENT_ID o SPOTIFY_CLIENT_SECRET en el archivo .env")

    auth_manager = SpotifyClientCredentials(
        client_id=client_id,
        client_secret=client_secret
    )
    return spotipy.Spotify(auth_manager=auth_manager)


def get_artist_info(artist_name: str) -> dict | None:
    sp = get_spotify_client()
    results = sp.search(q=f"artist:{artist_name}", type="artist", limit=1)
    items = results.get("artists", {}).get("items", [])

    if not items:
        return None

    # Pedimos el objeto completo del artista por ID
    artist_id = items[0]["id"]
    artist = sp.artist(artist_id)

    # Descomenta esta línea si quieres ver todas las claves que devuelve Spotify:
    # print("Claves disponibles:", list(artist.keys()))

    return {
        "id": artist.get("id"),
        "name": artist.get("name"),
        "popularity": artist.get("popularity"),
        "followers": artist.get("followers", {}).get("total"),
        "genres": artist.get("genres", []),
    }