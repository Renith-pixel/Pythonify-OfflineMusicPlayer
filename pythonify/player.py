import pygame


class MusicPlayer:

    def __init__(self):
        pygame.mixer.init()
        self.paused = False
        self.current_song = None

    def play(self, song):
        try:
            pygame.mixer.music.load(str(song))
            pygame.mixer.music.play()

            self.current_song = song
            self.paused = False

            print(f"\nNow playing: {song.name}")

        except pygame.error as error:
            print(f"Playback error: {error}")

    def pause_resume(self):
        if self.current_song is None:
            print("No song selected!")
            return

        if self.paused:
            pygame.mixer.music.unpause()
            self.paused = False
            print("Music resumed!")
        else:
            pygame.mixer.music.pause()
            self.paused = True
            print("Music paused!")

    def stop(self):
        pygame.mixer.music.stop()
        self.paused = False

    def set_volume(self, volume):
        volume = max(0.0, min(1.0, volume))
        pygame.mixer.music.set_volume(volume)
