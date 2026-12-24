import os
import json
import random

from pathlib import Path
from colorama import Fore, Style, init

from pythonify.library import scan_music, search_music
from pythonify.player import MusicPlayer

init(autoreset=True)

ROOT = Path(__file__).resolve().parent
MUSIC_DIR = ROOT / "music"
PLAYLIST_DIR = ROOT / "playlists"

PLAYLIST_DIR.mkdir(exist_ok=True)
MUSIC_DIR.mkdir(exist_ok=True)

GREEN = Fore.GREEN
CYAN = Fore.CYAN
YELLOW = Fore.YELLOW
RED = Fore.RED
RESET = Style.RESET_ALL

player = MusicPlayer()

songs = scan_music(MUSIC_DIR)
current_index = 0
shuffle = False


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def banner():
    print(CYAN + r"""
 ____        _______ _____ ______
|  _ \ _   _|__   __|  __ \___  /
| |_) | | | |  | |  | |__) | / /
|  __/| |_| |  | |  |  ___/ / /
|_|    \__, |  |_|  |_|    /_/
       |___/
    """)
    print(GREEN + "       YOUR PERSONAL MUSIC PLAYER")
    print("=" * 45)


def show_songs(library=None):
    if library is None:
        library = songs

    print(CYAN + "\nYOUR MUSIC LIBRARY")

    if not library:
        print(RED + "No music found!")
        print("Add MP3, WAV or OGG files to the music folder.")
        return

    for i, song in enumerate(library, 1):
        print(f"{GREEN}{i}. {song.name}")


def play_selected(library=None):
    global current_index

    if library is None:
        library = songs

    if not library:
        print(RED + "Your library is empty!")
        return

    show_songs(library)

    try:
        choice = int(input("\nEnter song number: "))

        if not 1 <= choice <= len(library):
            print(RED + "Invalid number!")
            return

        selected = library[choice - 1]

        if library is songs:
            current_index = choice - 1
        else:
            current_index = songs.index(selected) if selected in songs else 0

        player.play(selected)

    except ValueError:
        print(RED + "Please enter a number!")


def next_song():
    global current_index

    if not songs:
        print(RED + "No songs available!")
        return

    if shuffle:
        current_index = random.randrange(len(songs))
    else:
        current_index = (current_index + 1) % len(songs)

    player.play(songs[current_index])


def previous_song():
    global current_index

    if not songs:
        return

    current_index = (current_index - 1) % len(songs)
    player.play(songs[current_index])


def search():
    query = input("\nSearch for a song: ")

    results = search_music(songs, query)

    print(CYAN + "\nSEARCH RESULTS")

    if results:
        for i, song in enumerate(results, 1):
            print(f"{GREEN}{i}. {song.name}")

        if input("\nPlay a result? (y/n): ").lower() == "y":
            play_selected(results)
    else:
        print(RED + "No matching songs!")


def save_playlist():
    if not songs:
        print(RED + "No songs to save!")
        return

    name = input("Playlist name: ").strip()

    if not name or Path(name).name != name:
        print(RED + "Invalid playlist name!")
        return

    data = [
        str(song.relative_to(ROOT))
        for song in songs
    ]

    path = PLAYLIST_DIR / (name + ".json")

    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print(GREEN + "Playlist saved!")


def load_playlist():
    global songs, current_index

    files = list(PLAYLIST_DIR.glob("*.json"))

    if not files:
        print(RED + "No saved playlists!")
        return

    print(CYAN + "\nSAVED PLAYLISTS")

    for i, file in enumerate(files, 1):
        print(f"{i}. {file.stem}")

    try:
        choice = int(input("\nChoose playlist: "))

        if not 1 <= choice <= len(files):
            print(RED + "Invalid choice!")
            return

        with files[choice - 1].open(
            "r", encoding="utf-8"
        ) as file:
            data = json.load(file)

        loaded = []

        for item in data:
            path = (ROOT / item).resolve()

            if path.is_relative_to(MUSIC_DIR.resolve()):
                if path.is_file() and path.suffix.lower() in {
                    ".mp3", ".wav", ".ogg"
                }:
                    loaded.append(path)

        songs = loaded
        current_index = 0

        print(GREEN + f"Loaded {len(songs)} songs!")

    except (ValueError, OSError, json.JSONDecodeError):
        print(RED + "Could not load playlist!")


def refresh():
    global songs, current_index

    songs = scan_music(MUSIC_DIR)
    current_index = 0

    print(GREEN + f"Found {len(songs)} songs!")


def main():
    global shuffle

    while True:
        clear()
        banner()

        print(YELLOW + "\nMAIN MENU")
        print("1. Music library")
        print("2. Play a song")
        print("3. Pause / Resume")
        print("4. Next song")
        print("5. Previous song")
        print("6. Search music")
        print("7. Toggle shuffle")
        print("8. Save playlist")
        print("9. Load playlist")
        print("10. Refresh music library")
        print("11. Volume control")
        print("0. Exit")

        print("\n" + "=" * 45)

        if player.current_song:
            print(
                GREEN + "NOW PLAYING: "
                + player.current_song.name
            )

        print(
            CYAN + "SHUFFLE: "
            + ("ON" if shuffle else "OFF")
        )

        choice = input("\nChoose an option: ")

        if choice == "1":
            show_songs()

        elif choice == "2":
            play_selected()

        elif choice == "3":
            player.pause_resume()

        elif choice == "4":
            next_song()

        elif choice == "5":
            previous_song()

        elif choice == "6":
            search()

        elif choice == "7":
            shuffle = not shuffle
            print(GREEN + f"Shuffle: {shuffle}")

        elif choice == "8":
            save_playlist()

        elif choice == "9":
            load_playlist()

        elif choice == "10":
            refresh()

        elif choice == "11":
            try:
                volume = float(
                    input("Volume (0 to 100): ")
                )
                player.set_volume(volume / 100)
                print(GREEN + "Volume updated!")
            except ValueError:
                print(RED + "Invalid volume!")

        elif choice == "0":
            player.stop()
            print(GREEN + "Thanks for using PYTHONIFY!")
            break

        else:
            print(RED + "Invalid option!")

        input("\nPress ENTER to continue...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        player.stop()
        print("\nGoodbye!")
