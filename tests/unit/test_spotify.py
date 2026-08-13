from unittest.mock import Mock

from music_manager.providers.spotify import SpotifyProvider


def test_spotify_resolve(monkeypatch):
    monkeypatch.setenv("SPOTIFY_CLIENT_ID", "test-client-id")
    monkeypatch.setenv("SPOTIFY_CLIENT_SECRET", "test-client-secret")

    provider = SpotifyProvider()
    provider.spotify = Mock()
    provider.spotify.track = Mock(
        return_value={
            "name": "Test Song",
            "artists": [{"name": "Test Artist"}],
            "album": {
                "name": "Test Album",
                "images": [{"url": "https://example.com/art.jpg"}],
                "release_date": "2025-01-01",
            },
        }
    )

    provider.ytmusic.search = Mock(
        return_value=[{"videoId": "test-video-id"}]
    )

    track = provider.resolve(
        "https://open.spotify.com/track/11dFghVXANMlKmJXsNCbNl"
    )

    assert track.title == "Test Song"
    assert track.artists == ["Test Artist"]
    assert track.album == "Test Album"
    assert track.year == 2025
    assert track.artwork == "https://example.com/art.jpg"