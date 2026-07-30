from music_manager.services.downloader import Downloader
from music_manager.services.beets import Beets
from music_manager.services.navidrome import Navidrome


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
