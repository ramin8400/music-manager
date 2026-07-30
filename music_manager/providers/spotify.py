import os

import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from ytmusicapi import YTMusic

from music_manager.models.track import Track
from music_manager.providers.base import Provider


class SpotifyProvider(Provider):
    def __init__(self):
        self.spotify = spotipy.Spotify(
            auth_manager=SpotifyClientCredentials(
                client_id=os.environ["SPOTIFY_CLIENT_ID"],
                client_secret=os.environ["SPOTIFY_CLIENT_SECRET"],
            )
        )

        self.ytmusic = YTMusic()

    def supports(self, url: str) -> bool:
        return "open.spotify.com/track/" in url

    def resolve(self, url: str) -> Track:
        track = self.spotify.track(url)

        title = track["name"]
        artists = [a["name"] for a in track["artists"]]
        album = track["album"]["name"]
        artwork = track["album"]["images"][0]["url"]
        year = int(track["album"]["release_date"][:4])

        query = f"{artists[0]} {title}"
        results = self.ytmusic.search(query, filter="songs")

        if not results:
            raise ValueError("No YouTube Music match found")

        match = results[0]

        return Track(
            title=title,
            artists=artists,
            album=album,
            artwork=artwork,
            year=year,
            youtube_id=match["videoId"],
            source_url=url,
        )
