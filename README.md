# Pythonify-OfflineMusicPlayer
An Terminal Based Offline Music Player.

(Place your MP3, WAV, or OGG files inside `music/` or its subfolders.)

# 🎧 PYTHONIFY

### Your Personal Terminal Music Player

PYTHONIFY is a lightweight, terminal-based music player
built with Python and Pygame.

Enjoy your local music collection through a simple,
colorful command-line interface.

## ✨ Features

- 🎵 Local music library
- 📂 Recursive folder scanning
- ▶️ Play and pause music
- ⏭️ Next and previous tracks
- 🔀 Shuffle mode
- 🔎 Search songs
- 📃 Save custom playlists
- 📂 Load saved playlists
- 🔊 Volume control
- 🔄 Refresh music library

## 📁 Project Structure

```text
pythonify/
├── main.py
├── pythonify/
│   ├── __init__.py
│   ├── library.py
│   └── player.py
├── music/
│   └── .gitkeep
├── playlists/
│   └── .gitkeep
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/pythonify.git
```

### 2. Enter the project folder

```bash
cd pythonify
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your music

Put your audio files inside the `music/` folder.

Supported formats:

- MP3
- WAV
- OGG

Subfolders are supported too.

### 5. Run PYTHONIFY

```bash
python main.py
```

## 📱 Compatibility

- Windows
- Linux
- macOS
- Android (with a compatible Python environment)

Audio playback requires a working audio device
and a supported Pygame installation.

## 🔒 Privacy

Your personal music files and saved playlists
are excluded from Git uploads by default.

## 🛠️ Built With

- Python
- Pygame
- Colorama

## 🚀 Future Plans

- Album artwork
- Artist and album information
- Music visualizer
- Playback progress bar
- Better playlist management
- Automatic track progression

## 📜 License

MIT License

---

Made with ❤️ and Python.
