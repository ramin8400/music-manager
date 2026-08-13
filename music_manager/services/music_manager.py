from music_manager.services.downloader import Downloader
from music_manager.services.beets import Beets
from music_manager.services.navidrome import Navidrome
from music_manager.resolvers.ytmusic import YTMusicResolver
from music_manager.registry import ProviderRegistry


class MusicManager:
    def __init__(
        self,
        registry=None,
        resolver=None,
        downloader=None,
        beets=None,
        navidrome=None,
    ):
        self.registry = registry or ProviderRegistry()
        self.resolver = resolver or YTMusicResolver()
        self.downloader = downloader or Downloader()
        self.beets = beets or Beets()
        self.navidrome = navidrome or Navidrome()

    def stats(self):
        return self.beets.stats()

    def download(self, url: str):
        track = self.registry.resolve(url)
        candidate = self.resolver.resolve(track)
        track.audio_path = str(self.downloader.download(candidate))
        self.beets.import_file(track.audio_path)
        self.navidrome.scan()

    def search(self, query: str, limit: int = 10):
        return self.registry.search(query, limit=limit)