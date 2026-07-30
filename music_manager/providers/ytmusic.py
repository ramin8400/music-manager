from ytmusicapi import YTMusic

from .base import Provider
from music_manager.models.track import Track


class YTMusicProvider(Provider):
    def __init__(self):
        self.api = YTMusic()

    def supports(self, url: str) -> bool:
        return "music.youtube.com" in url

    def resolve(self, url: str) -> Track:
        video_id = url.split("v=")[1].split("&")[0]

        song = self.api.get_song(video_id)["videoDetails"]

        return Track(
            title=song["title"],
            artists=[song["author"]],
            youtube_id=video_id,
            source_url=url,
        )
