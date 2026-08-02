class MusicManagerError(Exception):
    """Base exception for all application errors."""


class ProviderError(MusicManagerError):
    pass


class ResolutionError(MusicManagerError):
    pass


class DownloadError(MusicManagerError):
    pass


class ImportError(MusicManagerError):
    pass


class BeetsImportError(Exception):
    pass
