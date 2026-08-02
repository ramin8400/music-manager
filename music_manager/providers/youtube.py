import json
import subprocess

from music_manager.models.track import Track
from music_manager.providers.base import Provider
from music_manager.exceptions import ProviderError


class YouTubeProvider(Provider):
    def supports(self, url: str) -> bool:
        return "youtube.com" in url or "youtu.be" in url

    def resolve(self, url: str) -> Track:
        try:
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
        except subprocess.CalledProcessError as e:
            raise ProviderError("Unable to read YouTube video") from e
        data = json.loads(result.stdout)

        return Track(
            title=data.get("title", ""),
            artists=[data.get("uploader", "Unknown")],
            source_url=url,
        )
