from dataclasses import dataclass


@dataclass
class Track:
    title: str
    artists: list[str]

    album: str | None = None
    year: int | None = None

    track_number: int | None = None

    artwork: str | None = None

    source_url: str | None = None
    audio_path: str | None = None
