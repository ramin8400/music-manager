from music_manager.registry import ProviderRegistry


def test_youtube_provider():
    registry = ProviderRegistry()

    track = registry.resolve("https://www.youtube.com/watch?v=XsZZQPKLChY")

    assert track is not None
    assert track.source_url == "https://www.youtube.com/watch?v=XsZZQPKLChY"
    assert track.title
    assert track.artists