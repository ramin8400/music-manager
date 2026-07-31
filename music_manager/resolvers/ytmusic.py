from ytmusicapi import YTMusic

from music_manager.models.track import Track
from music_manager.models.download_candidate import DownloadCandidate


class YTMusicResolver:
    def __init__(self):
        self.ytmusic = YTMusic()

    def resolve(self, track: Track) -> DownloadCandidate:
        query = " ".join(track.artists) + " " + track.title

        results = self.ytmusic.search(query, filter="songs")

        if not results:
            raise ValueError("No download source found")

        best = results[0]

        return DownloadCandidate(
            url=f"https://www.youtube.com/watch?v={best['videoId']}",
            title=best["title"],
            confidence=1.0,
        )
