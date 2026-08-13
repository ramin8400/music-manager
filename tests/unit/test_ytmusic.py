from music_manager.registry import ProviderRegistry


def test_ytmusic():
    registry = ProviderRegistry()

    track = registry.resolve(
        "https://music.youtube.com/watch?v=XsZZQPKLChY"
    )

    assert track is not None
    assert track.source_url == "https://music.youtube.com/watch?v=XsZZQPKLChY"
    assert track.title
    assert track.artists

from unittest.mock import Mock

from music_manager.providers.ytmusic import YTMusicProvider


def test_ytmusic_search():
    provider = YTMusicProvider()

    provider.api.search = Mock(
        return_value=[
            {
                "videoId": "test-video-id",
                "title": "On & On",
                "artists": [
                    {"name": "Cartoon"},
                    {"name": "Jéja"},
                ],
                "album": {
                    "name": "NCS Release",
                },
            }
        ]
    )

    results = provider.search("Cartoon On & On")

    assert len(results) == 1

    track = results[0]

    assert track.title == "On & On"
    assert track.artists == ["Cartoon", "Jéja"]
    assert track.album == "NCS Release"
    assert (
        track.source_url
        == "https://music.youtube.com/watch?v=test-video-id"
    )

    provider.api.search.assert_called_once_with(
        "Cartoon On & On",
        filter="songs",
        limit=10,
    )