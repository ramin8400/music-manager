from unittest.mock import Mock
from music_manager.providers.spotify import SpotifyProvider


def test_spotify_resolve():
    provider = SpotifyProvider()

    provider.spotify.track = Mock(
        return_value={
            "name": "Test Song",
            "artists": [{"name": "Test Artist"}],
            "album": {"name": "Test Album"},
        }
    )

    track = provider.resolve("https://open.spotify.com/track/11dFghVXANMlKmJXsNCbNl")

    assert track.title == "Test Song"
    assert track.artist == "Test Artist"
