r"""Python Zero-to-Practice | 12F Design patterns | Lesson 10: Iterator

Iterator is a behavioral pattern that visits items one at a time without
exposing how they are stored.

Run:  python 12F_10_iterator.py

Expected output:
    Intro
    Outro
"""

class Playlist:
    def __init__(self):
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    def __iter__(self):                 # called by the for loop
        for song in self.songs:
            yield song                  # hand out one song at a time

playlist = Playlist()
playlist.add("Intro")
playlist.add("Outro")
for song in playlist:
    print(song)
