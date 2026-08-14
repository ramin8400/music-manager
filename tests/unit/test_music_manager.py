from pathlib import Path

from music_manager.models.download_candidate import DownloadCandidate
from music_manager.models.track import Track
from music_manager.services.music_manager import MusicManager
from music_manager.exceptions import DownloadError


def test_music_manager_download_pipeline():
    track = Track(
        title="On & On",
        artists=["Cartoon"],
    )

    candidate = DownloadCandidate(
        url="https://www.youtube.com/watch?v=XsZZQPKLChY",
        title="On & On",
        artist="Cartoon",
        confidence=1.0,
    )

    calls = []

    class FakeRegistry:
        def resolve(self, url):
            calls.append(("registry", url))
            return track

    class FakeResolver:
        def resolve(self, resolved_track):
            calls.append(("resolver", resolved_track))
            return candidate

    class FakeDownloader:
        def download(self, resolved_candidate):
            calls.append(("downloader", resolved_candidate))
            return Path("/music/downloads/Cartoon - On & On.mp3")

    class FakeTagger:
        def tag(self, path, track):
            calls.append(("tagger", path, track))

    class FakeBeets:
        def import_file(self, path):
            calls.append(("beets", path))

    class FakeNavidrome:
        def scan(self):
            calls.append(("navidrome",))

    manager = MusicManager(
        registry=FakeRegistry(),
        resolver=FakeResolver(),
        downloader=FakeDownloader(),
        beets=FakeBeets(),
        navidrome=FakeNavidrome(),
        tagger=FakeTagger(),
    )

    manager.download("https://www.youtube.com/watch?v=XsZZQPKLChY")

    assert track.audio_path == "/music/downloads/Cartoon - On & On.mp3"

    assert [call[0] for call in calls] == [
        "registry",
        "resolver",
        "downloader",
        "tagger",
        "beets",
        "navidrome",
    ]

def test_music_manager_stops_pipeline_when_download_fails():
    track = Track(
        title="On & On",
        artists=["Cartoon"],
    )

    candidate = DownloadCandidate(
        url="https://www.youtube.com/watch?v=XsZZQPKLChY",
        title="On & On",
        artist="Cartoon",
        confidence=1.0,
    )

    calls = []

    class FakeRegistry:
        def resolve(self, url):
            calls.append("registry")
            return track

    class FakeResolver:
        def resolve(self, resolved_track):
            calls.append("resolver")
            return candidate

    class FakeDownloader:
        def download(self, resolved_candidate):
            calls.append("downloader")
            raise DownloadError("download failed")

    class FakeBeets:
        def import_file(self, path):
            calls.append("beets")

    class FakeNavidrome:
        def scan(self):
            calls.append("navidrome")

    manager = MusicManager(
        registry=FakeRegistry(),
        resolver=FakeResolver(),
        downloader=FakeDownloader(),
        beets=FakeBeets(),
        navidrome=FakeNavidrome(),
    )

    try:
        manager.download("https://www.youtube.com/watch?v=XsZZQPKLChY")
    except DownloadError:
        pass
    else:
        raise AssertionError("Expected DownloadError")

    assert calls == [
        "registry",
        "resolver",
        "downloader",
    ]

    assert track.audio_path is None

def test_music_manager_search():
    track = Track(
        title="On & On",
        artists=["Cartoon"],
    )

    class FakeSearchProvider:
        def search(self, query, limit=10):
            assert query == "Cartoon On & On"
            assert limit == 10
            return [track]

    manager = MusicManager.__new__(MusicManager)

    class FakeRegistry:
        def search(self, query, limit=10):
            assert query == "Cartoon On & On"
            assert limit == 10
            return [track]

    manager.registry = FakeRegistry()

    results = manager.search("Cartoon On & On")

    assert results == [track]

