import json
import subprocess

from music_manager.models.track import Track
from music_manager.providers.base import Provider


class YouTubeProvider(Provider):
    def supports(self, url: str) -> bool:
        return "youtube.com" in url or "youtu.be" in url

    def resolve(self, url: str) -> Track:

        result = subprocess.run(
            [
                "yt-dlp",
                "--dump-single-json",
                url,
            ],
            capture_output=True,
            text=True,
            check=True,
        )

        data = json.loads(result.stdout)

        return Track(
            title=data.get("title", ""),
            artists=[data.get("uploader", "Unknown")],
            youtube_id=data.get("id"),
            source_url=url,
        )
