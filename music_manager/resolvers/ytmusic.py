from ytmusicapi import YTMusic

from music_manager.models.track import Track
from music_manager.models.download_candidate import DownloadCandidate
from music_manager.exceptions import ResolutionError


class YTMusicResolver:
    def __init__(self):
        self.ytmusic = YTMusic()

    def resolve(self, track: Track) -> DownloadCandidate:
        # Direct YouTube URL: don't search again
        if track.source_url:
            return DownloadCandidate(
                url=track.source_url,
                title=track.title,
                artist=", ".join(track.artists),
                confidence=1.0,
                album=track.album,
                year=track.year,
            )

        query = f"{' '.join(track.artists)} {track.title}"

        results = self.ytmusic.search(query, filter="songs")

        if not results:
            raise ResolutionError(f"No YouTube Music result found for '{track.title}'")

        best = results[0]

        return DownloadCandidate(
            url=f"https://www.youtube.com/watch?v={best['videoId']}",
            title=track.title,
            artist=", ".join(track.artists),
            confidence=1.0,
            album=track.album,
            year=track.year,
        )
