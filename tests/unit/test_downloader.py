from music_manager.models.download_candidate import DownloadCandidate
from music_manager.services.downloader import Downloader


def test_downloader():
    candidate = DownloadCandidate(
        url="https://www.youtube.com/watch?v=XsZZQPKLChY",
        title="On & On",
        confidence=1.0,
    )

    Downloader().download(candidate)
