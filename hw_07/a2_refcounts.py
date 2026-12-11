import sys


class Poster:
    pass


wall = Poster()
shelf = [wall]
lookup = {"w": wall}
extra = wall
# Predictions: 5, 4, 3, 2 (the holders, plus one for the argument of the call).
print(sys.getrefcount(wall))
del extra
print(sys.getrefcount(wall))
shelf.clear()
print(sys.getrefcount(wall))
del lookup["w"]
print(sys.getrefcount(wall))
