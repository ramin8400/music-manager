import subprocess


class Downloader:
    DOWNLOAD_DIR = "/music/downloads"

    def download(self, url: str):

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
                url,
            ],
            check=True,
        )
