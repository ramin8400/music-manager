from dataclasses import dataclass
from pathlib import Path


@dataclass
class Track:
    title: str
    artists: list[str]

    album: str | None = None
    album_artist: str | None = None

    track_number: int | None = None
    disc_number: int | None = None
    year: int | None = None
    genre: str | None = None

    artwork: str | None = None

    youtube_id: str | None = None
    source_url: str | None = None
    audio_path: str | None = None
