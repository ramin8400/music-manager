from music_manager.models.track import Track
from music_manager.resolvers.ytmusic import YTMusicResolver


def test_resolver():
    resolver = YTMusicResolver()

    track = Track(
        title="On & On",
        artists=["Cartoon", "Jéja", "Daniel Levi"],
    )

    candidate = resolver.resolve(track)

    assert candidate.url.startswith("https://www.youtube.com/watch?v=")
    assert candidate.title
    assert candidate.confidence > 0
