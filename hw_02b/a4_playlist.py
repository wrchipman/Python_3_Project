"""A playlist generic over the kind of track it holds."""

from typing import Generic, TypeVar


class Track:
    def __init__(self, title: str, seconds: int) -> None:
        self.title = title
        self.seconds = seconds


class Song(Track):
    def __init__(self, title: str, seconds: int, artist: str) -> None:
        super().__init__(title, seconds)
        self.artist = artist


class Podcast(Track):
    def __init__(self, title: str, seconds: int, host: str) -> None:
        super().__init__(title, seconds)
        self.host = host


TrackT = TypeVar("TrackT", bound=Track)


def longest_track(a: TrackT, b: TrackT) -> TrackT:
    return a if a.seconds >= b.seconds else b


class Playlist(Generic[TrackT]):
    def __init__(self) -> None:
        self._tracks: list[TrackT] = []

    def add(self, track: TrackT) -> None:
        self._tracks.append(track)

    def longest(self) -> TrackT:
        return max(self._tracks, key=lambda track: track.seconds)

    def titles(self) -> list[str]:
        return [track.title for track in self._tracks]

    def tracks(self) -> list[TrackT]:
        return list(self._tracks)


if __name__ == "__main__":
    mix: Playlist[Song] = Playlist()
    mix.add(Song("Dawn", 200, "A"))
    mix.add(Song("Dusk", 245, "B"))
    print(mix.longest().title, mix.titles())
