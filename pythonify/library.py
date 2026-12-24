from pathlib import Path

SUPPORTED_FORMATS = {".mp3", ".wav", ".ogg"}


def scan_music(folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)

    songs = [
        path for path in folder.rglob("*")
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_FORMATS
    ]

    return sorted(songs, key=lambda p: p.name.lower())


def search_music(songs, query):
    query = query.lower()

    return [
        song for song in songs
        if query in song.name.lower()
    ]
