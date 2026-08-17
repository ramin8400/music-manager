from pathlib import Path
import subprocess

from music_manager.models.download_candidate import DownloadCandidate
from music_manager.exceptions import DownloadError


class Downloader:
    DOWNLOAD_DIR = Path("/music/downloads")

    def download(self, candidate: DownloadCandidate) -> Path:
        try:
            result = subprocess.run(
                [
                    "yt-dlp",
                    "--extract-audio",
                    "--audio-format",
                    "mp3",
                    "--embed-metadata",
                    "--embed-thumbnail",
                    "--remote-components",
                    "ejs:github",
                    "--extractor-args",
                    "youtube:player_client=web_embedded",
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

        except subprocess.CalledProcessError as e:
            error = (e.stderr or e.stdout or "").strip()

            raise DownloadError(
                f"yt-dlp download failed: {error}"
            ) from e

        paths = [
            Path(line.strip())
            for line in result.stdout.splitlines()
            if line.strip()
        ]

        for path in reversed(paths):
            if path.is_file():
                return path

        raise DownloadError(
            "yt-dlp completed but the downloaded file could not be found"
        )