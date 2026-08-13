from pathlib import Path

from music_manager.models.download_candidate import DownloadCandidate
from music_manager.services.downloader import Downloader


def test_downloader(monkeypatch):
    candidate = DownloadCandidate(
        url="https://www.youtube.com/watch?v=XsZZQPKLChY",
        title="On & On",
        artist="Cartoon",
        confidence=1.0,
    )

    def fake_run(*args, **kwargs):
        class FakeResult:
            stdout = "/music/downloads/Cartoon - On & On.mp3"

        return FakeResult()

    monkeypatch.setattr(
        "music_manager.services.downloader.subprocess.run",
        fake_run,
    )

    result = Downloader().download(candidate)

    assert result == Path("/music/downloads/Cartoon - On & On.mp3")