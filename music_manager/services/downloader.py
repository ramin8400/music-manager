from music_manager.models.download_candidate import DownloadCandidate
import subprocess


class Downloader:
    DOWNLOAD_DIR = "/music/downloads"

    def download(self, candidate: DownloadCandidate):

        subprocess.run(
            [
                "yt-dlp",
                "--extract-audio",
                "--embed-metadata",
                "--embed-thumbnail",
                "-P",
                self.DOWNLOAD_DIR,
                "-o",
                "%(artist)s - %(title)s.%(ext)s",
                candidate.url,
            ],
            check=True,
        )
