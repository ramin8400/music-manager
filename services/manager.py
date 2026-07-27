from .downloader import Downloader
from .beets import Beets
from .navidrome import Navidrome


class MusicManager:
    def __init__(self):
        self.downloader = Downloader()
        self.beets = Beets()
        self.navidrome = Navidrome()

    def stats(self):
        return self.beets.stats()

    def download(self, url: str):
        self.downloader.download(url)
        self.beets.import_downloads()
        self.navidrome.scan()
