from pathlib import Path

from music_manager.models.download_candidate import DownloadCandidate
from music_manager.services.downloader import Downloader


def test_downloader(monkeypatch, tmp_path):
    candidate = DownloadCandidate(
        url="https://www.youtube.com/watch?v=XsZZQPKLChY",
        title="On & On",
        artist="Cartoon",
        confidence=1.0,
    )

    downloaded_file = tmp_path / "Cartoon - On & On.mp3"
    downloaded_file.touch()

    monkeypatch.setattr(
        Downloader,
        "DOWNLOAD_DIR",
        tmp_path,
    )

    def fake_run(*args, **kwargs):
        class FakeResult:
            stdout = str(downloaded_file)

        return FakeResult()

    monkeypatch.setattr(
        "music_manager.services.downloader.subprocess.run",
        fake_run,
    )

    result = Downloader().download(candidate)

    assert result == downloaded_file