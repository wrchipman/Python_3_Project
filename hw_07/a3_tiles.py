"""A tile cache that does not keep tiles alive."""

from weakref import WeakValueDictionary


class Tile:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y


TILES: WeakValueDictionary[tuple[int, int], Tile] = WeakValueDictionary()


def load_tile(x: int, y: int) -> Tile:
    tile = TILES.get((x, y))
    if tile is None:
        tile = Tile(x, y)
        TILES[(x, y)] = tile
    return tile


if __name__ == "__main__":
    tile = load_tile(1, 2)
    print(load_tile(1, 2) is tile)
    old_id = id(tile)
    del tile
    print((1, 2) in TILES)
    again = load_tile(1, 2)
    print((1, 2) in TILES)
