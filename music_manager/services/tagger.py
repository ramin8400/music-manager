from pathlib import Path

from mutagen import File
from mutagen.id3 import ID3, ID3NoHeaderError, TIT2, TPE1, TALB, TDRC, TRCK

from music_manager.models.track import Track


class Tagger:
    def tag(self, path: Path, track: Track) -> None:
        audio = File(path, easy=False)

        if audio is None:
            raise ValueError(f"Unable to read audio file: {path}")

        try:
            tags = audio.tags
        except Exception:
            tags = None

        if tags is None:
            try:
                audio.add_tags()
            except Exception:
                pass

        # yt-dlp normally produces Opus files in our setup.
        # Handle Vorbis/Opus comments through mutagen's generic interface.
        if path.suffix.lower() in {".opus", ".ogg", ".flac"}:
            audio = File(path, easy=True)

            if audio is None:
                raise ValueError(f"Unable to read audio file: {path}")

            audio["title"] = track.title
            audio["artist"] = track.artists

            if track.album:
                audio["album"] = track.album

            if track.year:
                audio["date"] = str(track.year)

            if track.track_number:
                audio["tracknumber"] = str(track.track_number)

            audio.save()
            return

        # ID3-based formats such as MP3.
        if path.suffix.lower() == ".mp3":
            try:
                tags = ID3(path)
            except ID3NoHeaderError:
                tags = ID3()

            tags.delall("TIT2")
            tags.delall("TPE1")
            tags.delall("TALB")
            tags.delall("TDRC")
            tags.delall("TRCK")

            tags.add(TIT2(encoding=3, text=track.title))
            tags.add(TPE1(encoding=3, text=track.artists))

            if track.album:
                tags.add(TALB(encoding=3, text=track.album))

            if track.year:
                tags.add(TDRC(encoding=3, text=str(track.year)))

            if track.track_number:
                tags.add(TRCK(encoding=3, text=str(track.track_number)))

            tags.save(path)
            return