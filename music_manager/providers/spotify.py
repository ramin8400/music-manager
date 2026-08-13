import os

import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from ytmusicapi import YTMusic

from music_manager.models.track import Track
from music_manager.providers.base import Provider
from music_manager.exceptions import ProviderError
from spotipy.exceptions import SpotifyException


class SpotifyProvider(Provider):
    def __init__(self):
        self.spotify = None
        self.ytmusic = YTMusic()

    def _get_spotify(self):
        if self.spotify is None:
            try:
                client_id = os.environ["SPOTIFY_CLIENT_ID"]
                client_secret = os.environ["SPOTIFY_CLIENT_SECRET"]
            except KeyError as e:
                raise ProviderError(
                    "Spotify credentials are not configured"
                ) from e

            self.spotify = spotipy.Spotify(
                auth_manager=SpotifyClientCredentials(
                    client_id=client_id,
                    client_secret=client_secret,
                )
            )

        return self.spotify

    def supports(self, url: str) -> bool:
        return "open.spotify.com/track/" in url

    def resolve(self, url: str) -> Track:
        try:
            track = self._get_spotify().track(url)
        except SpotifyException as e:
            raise ProviderError(f"Spotify error: {e}") from e

        title = track["name"]
        artists = [a["name"] for a in track["artists"]]
        album = track["album"]["name"]
        artwork = track["album"]["images"][0]["url"]
        year = int(track["album"]["release_date"][:4])

        query = f"{artists[0]} {title}"
        results = self.ytmusic.search(query, filter="songs")

        if not results:
            raise ProviderError("Spotify API unavailable")

        match = results[0]

        return Track(
            title=title,
            artists=artists,
            album=album,
            artwork=artwork,
            year=year,
            source_url=url,
        )
