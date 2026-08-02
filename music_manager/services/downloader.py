from pathlib import Path
import subprocess

from music_manager.models.download_candidate import DownloadCandidate


class Downloader:
    DOWNLOAD_DIR = Path("/music/downloads")

    def download(self, candidate: DownloadCandidate) -> Path:
        result = subprocess.run(
            [
                "yt-dlp",
                "--extract-audio",
                "--embed-metadata",
                "--embed-thumbnail",
                "--print",
                "after_move:filepath",
                "-P",
                str(self.DOWNLOAD_DIR),
                "-o",
                "%(artist)s - %(title)s.%(ext)s",
                candidate.url,
            ],
            check=True,
            capture_output=True,
            text=True,
        )

        return Path(result.stdout.strip())
