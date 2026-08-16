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

        thumbnail = None

        thumbnails = song.get("thumbnail", {}).get("thumbnails", [])

        if thumbnails:
            thumbnail = thumbnails[-1].get("url")

        return Track(
            title=song["title"],
            artists=[song["author"]],
            artwork=thumbnail,
            source_url=url,
        )

    def search(self, query: str, limit: int = 10) -> list[Track]:
        results = self.api.search(
            query,
            filter="songs",
            limit=limit,
        )

        tracks = []

        for result in results:
            artists = [
                artist["name"]
                for artist in result.get("artists", [])
            ]

            album = result.get("album")
            album_name = album.get("name") if album else None

            thumbnail = None

            thumbnails = result.get("thumbnails", [])

            if thumbnails:
                thumbnail = thumbnails[-1].get("url")

            tracks.append(
                Track(
                    title=result.get("title", ""),
                    artists=artists,
                    album=album_name,
                    artwork=thumbnail,
                    source_url=(
                        f"https://music.youtube.com/watch?v="
                        f"{result['videoId']}"
                    ),
                )
            )

        return tracks