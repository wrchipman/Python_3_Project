from a4_playlist import Playlist, Podcast, Song, longest_track

mix: Playlist[Song] = Playlist()
reveal_type(mix.longest())
mix.add(Podcast("Talk", 900, "H"))  # must be flagged
reveal_type(longest_track(Song("a", 1, "x"), Song("b", 2, "y")))
reveal_type(longest_track(Song("a", 1, "x"), Podcast("t", 2, "h")))
