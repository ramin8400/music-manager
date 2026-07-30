from music_manager.registry import ProviderRegistry


def test_ytmusic():
    registry = ProviderRegistry()

    track = registry.resolve("https://music.youtube.com/watch?v=XsZZQPKLChY")

    assert track is not None
    assert track.youtube_id == "XsZZQPKLChY"
    assert track.title
    assert track.artists
