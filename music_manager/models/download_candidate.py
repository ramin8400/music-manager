from dataclasses import dataclass


@dataclass
class DownloadCandidate:
    url: str

    title: str
    artist: str

    confidence: float

    album: str | None = None
    track: int | None = None
    year: int | None = None
