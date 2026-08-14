from pathlib import Path

from music_manager.services.downloader import Downloader
from music_manager.services.beets import Beets
from music_manager.services.navidrome import Navidrome
from music_manager.services.tagger import Tagger
from music_manager.resolvers.ytmusic import YTMusicResolver
from music_manager.registry import ProviderRegistry
from music_manager.models.track import Track


class MusicManager:
    def __init__(
        self,
        registry=None,
        resolver=None,
        downloader=None,
        beets=None,
        navidrome=None,
        tagger=None,
    ):
        self.registry = registry or ProviderRegistry()
        self.resolver = resolver or YTMusicResolver()
        self.downloader = downloader or Downloader()
        self.beets = beets or Beets()
        self.navidrome = navidrome or Navidrome()
        self.tagger = tagger or Tagger()

    def stats(self):
        return self.beets.stats()

    def search(self, query: str, limit: int = 10):
        return self.registry.search(query, limit=limit)

    def download(
        self,
        url: str,
        title: str | None = None,
        artist: str | None = None,
        album: str | None = None,
        year: int | None = None,
    ):
        track = self.registry.resolve(url)

        if title:
            track.title = title

        if artist:
            track.artists = [
                value.strip()
                for value in artist.split(",")
                if value.strip()
            ]

        if album:
            track.album = album

        if year:
            track.year = year

        candidate = self.resolver.resolve(track)

        track.audio_path = str(
            self.downloader.download(candidate)
        )

        self.tagger.tag(
            path=Path(track.audio_path),
            track=track,
        )

        self.beets.import_file(track.audio_path)
        self.navidrome.scan()

        return track